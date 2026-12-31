#!/usr/bin/env python3
"""linkedin-inbox: LinkedIn messages through the signed-in OpenClaw browser.

Calls LinkedIn's own internal messaging API (Voyager) from inside a tab of the
openclaw Chrome profile, so no cookies leave the browser. The tab sits on
linkedin.com/robots.txt, never on /messaging/, so nothing is opened in the UI and no
conversation is marked as read. Reading never writes anything to LinkedIn. Only when LinkedIn's session
cookie is gone (it ends with the browser, the sign-in doesn't) does that tab open the feed, once, to get it back.

  linkedin-inbox list [--unread] [--limit N] [--json]
  linkedin-inbox show N|NAME [--limit N] [--json]   (N = number from `list`)
  linkedin-inbox send (--to N|NAME | --profile SLUG) --text TEXT [--send-id ID] [--yes] [--json]
  linkedin-inbox reply --conversation URN --send-id ID --yes < approved-text
  linkedin-inbox react --conversation URN --message URN --emoji E [--remove] --send-id ID --yes  (JSON)
  linkedin-inbox sync --since MS                    (JSON for the personal assistant)
  linkedin-inbox history --since MS --until MS      (JSON: one small page of older messages, for history)
  linkedin-inbox connections [--start N]             (JSON: one page of connections, for the Graph)
  linkedin-inbox catch-up --kind job|birthday        (JSON: who is on that page of My Network, Catch up)
  linkedin-inbox verify --send-id ID                 (JSON: did that send land?)
  linkedin-inbox invite --profile SLUG [--note TEXT] [--send-id ID] [--yes] [--json]
  linkedin-inbox relationship --profile SLUG [--profile SLUG ...]  (JSON: connected yet?)
  linkedin-inbox verify-invite --send-id ID          (JSON: did that invite go out?)
  linkedin-inbox discover                           (refresh LinkedIn's query ids)
  linkedin-inbox send-people                        (JSON: who each logged send went to)
  linkedin-inbox forget-sends < {"tokens": [...]}   (Delete permanently: who and what go, the salted id stays)

`send` and `invite` only preview the resolved recipient unless --yes is given. Only run them
with --yes for a message or invite the owner explicitly approved. Every write is logged before
and after in SENDS_LOG; a --send-id that already has a sent or uncertain entry is never sent
again. An invite to someone already connected or already invited is skipped, not sent.
LINKEDIN_INBOX_DRY_RUN=1 makes --yes log what it would write and write nothing.

Holds the shared browser lease (integrations/browser-lease.py) while it runs. Reads and the
original send command close their own tabs. Dashboard replies reuse one separate neutral tab.
Used by connectors/linkedin.py and next_actions.py.
"""
import argparse, contextlib, json, os, subprocess, sys, time, traceback, uuid, re
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import browser_cdp  # noqa: E402
sys.path.insert(1, str(Path(__file__).resolve().parent.parent))
import portable  # noqa: E402

LEASE = Path(__file__).resolve().parent / 'browser-lease.py'
OWNER = 'linkedin-inbox-' + str(os.getpid()) + '-' + uuid.uuid4().hex[:6]
PROFILE = os.environ.get('LINKEDIN_INBOX_BROWSER_PROFILE', 'openclaw')
# A DevTools address (e.g. http://127.0.0.1:9222) to talk to the browser directly instead of through OpenClaw.
CDP = os.environ.get('LINKEDIN_INBOX_BROWSER_CDP', '')
NEUTRAL_URL = 'https://www.linkedin.com/robots.txt'
FEED_URL = 'https://www.linkedin.com/feed/'
FEED_SECONDS, BACK_SECONDS = 12, 5  # with the reply itself (18 s) well within the 55 s an approved reply gets
# LinkedIn rotates these hashes now and then; `discover` refreshes them into IDS_FILE.
DEFAULT_IDS = {
    'conversations': 'messengerConversations.0d5e6781bbee71c3e51c8843c6519f48',
    'messages': 'messengerMessages.5846eeb71c981f11e0134cb6626cc314',
    'conversation_pages': 'messengerConversations.db23ac94a546670956b37f89cf64a070',
    'message_pages': 'messengerMessages.1561582483b8a511147478d8c099b03d',
}
IDS_FILE = Path.home() / '.config/linkedin-inbox/query-ids.json'
# What My Network > Connections asks for (`connections`); a newer one LinkedIn rolls out answers 400 and stops the day.
CONNECTIONS_DECORATION = 'com.linkedin.voyager.dash.deco.web.mynetwork.ConnectionListWithProfile-16'
# My Network > Catch up: one page a kind, so the address says what an item is. The work anniversaries' page is never asked for.
CATCH_UP = {'job': '/mynetwork/catch-up/job_changes/', 'birthday': '/mynetwork/catch-up/birthday/'}
SENDS_LOG = Path.home() / '.local/share/linkedin-inbox/sends.jsonl'
# Categories outside INBOX that `sync` also checks for recent activity (one page each per scan): an archived
# conversation stays ARCHIVE without INBOX, and a message request may not be in INBOX either.
SIDE_CATEGORIES = ['ARCHIVE', 'MESSAGE_REQUEST']

JS = r"""
async () => {
  const P = __PARAMS__;
  if (location.host !== 'www.linkedin.com' || document.readyState === 'loading') return {error: 'not-ready'};
  const csrf = (document.cookie.match(/JSESSIONID="?([^";]+)/) || [])[1];
  if (!csrf) return {error: 'signed-out', csrf: false};  // nothing was asked or sent: with_cookie may try again
  const h = {'csrf-token': csrf, 'accept': 'application/vnd.linkedin.normalized+json+2.1',
             'x-restli-protocol-version': '2.0.0'};
  const checkpoint = (r) => r.redirected && /\/(checkpoint|authwall|challenge)/.test(r.url || '');
  const get = async (u) => { const r = await fetch(u, {headers: h, credentials: 'include', signal: AbortSignal.timeout(12000)});
    if (checkpoint(r)) throw Object.assign(Error('security check'), {code: 'security-check'});
    // Only 401 means signed out; a 403 can be a checkpoint or a refused query on a signed-in browser.
    if (r.status === 401) throw Object.assign(Error('signed-out'), {code: 'signed-out'});
    if (!r.ok) throw Object.assign(Error('http ' + r.status), {code: 'query-failed', status: r.status});
    return r.json(); };
  const gql = (id, vars) => get('/voyager/api/voyagerMessagingGraphQL/graphql?queryId=' + id + '&variables=' + vars);
  // Rest.li variables: URNs must have ( ) , percent-encoded too, or LinkedIn answers 400.
  const enc = (v) => encodeURIComponent(v).replace(/\(/g, '%28').replace(/\)/g, '%29');
  const txt = (t) => (t && typeof t === 'object') ? (t.text || '') : (t || '');
  try {
    const me = await get('/voyager/api/me');
    const meUrn = String(me.data && me.data['*miniProfile'] || '').replace('fs_miniProfile', 'fsd_profile');
    if (!meUrn.startsWith('urn:li:fsd_profile:')) return {error: 'signed-out'};
    const byUrn = {}, receipts = new Map();
    const absorb = j => {
      const included = j.included || [];
      included.forEach(x => { byUrn[x.entityUrn] = x; });
      if (P.mode !== 'sync') return;
      for (const c of included) {
        if (!/messenger\.Conversation$/.test(c.$type) || (c.categories || []).includes('SPAM')) continue;
        for (const r of seen(c)) {
          const key = r.urn;
          if (receipts.has(key) ? r.at > receipts.get(key).at : receipts.size < 300)
            receipts.set(key, {...r, conversation:c.entityUrn});
        }
      }
    };
    const person = (pUrn) => { const p = byUrn[pUrn]; const m = p && p.participantType && (p.participantType.member || p.participantType.organization || p.participantType.custom);
      if (!m) return {name: 'Unknown', me: false};
      const name = [txt(m.firstName), txt(m.lastName)].filter(Boolean).join(' ') || txt(m.name) || 'Unknown';
      // Their profile link and photo come with the participant (no extra request): the artifact nearest 200 px.
      const pic = m.profilePicture || {}, arts = (pic.artifacts || []).filter(x => x && x.fileIdentifyingUrlPathSegment)
        .sort((x, y) => Math.abs((x.width || 0) - 200) - Math.abs((y.width || 0) - 200));
      return {name, headline: txt(m.headline), url: typeof m.profileUrl === 'string' ? m.profileUrl : '',
              photo: pic.rootUrl && arts[0] ? pic.rootUrl + arts[0].fileIdentifyingUrlPathSegment : '', me: pUrn.endsWith(meUrn)}; };
    // Keep the description, never the asset, preview or download URL. The normalized reply can carry
    // linked entities in included; use a title already there, without following a reference over the network.
    const plainName = value => {
      const name = txt(value);
      return typeof name === 'string' && !/https?:\/\/|\/\/\S+\?/i.test(name)
        ? [...name.replace(/\s+/g, ' ').trim().slice(0, 240)].slice(0, 120).join('') : '';
    };
    const attachments = m => {
      const out = [];
      for (const part of (Array.isArray(m.renderContent) ? m.renderContent.slice(0, 30) : [])) {
        const host = part?.hostUrnData;
        const linked = host && byUrn[host.hostUrn];
        const post = part?.sharedPost || (host?.type === 'FEED_UPDATE' ? host : null);
        const profile = part?.sharedProfile || (['PROFILE', 'MEMBER_PROFILE'].includes(host?.type) ? host : null);
        const forward = part?.forwardedMessageContent;
        const file = part?.file;
        const kind = file ? 'file' : post ? 'post' : profile ? 'profile' : forward ? 'forwarded' : '';
        const media = part?.vectorImage ? 'photo' : part?.externalMedia || part?.video ? 'video' : part?.audio ? 'voice' : '';
        if (!kind && media) {
          out.push({kind: media});
          if (out.length === 10) break;
          continue;
        }
        const name = plainName(file?.name || file?.fileName || post?.title || profile?.title || profile?.name
          || ((post || profile) && linked?.title) || (profile && linked?.name)
          || forward?.title || forward?.originalMessage?.subject);
        if (!kind || !name) continue;
        const type = file?.mediaType || file?.mimeType, size = file?.byteSize ?? file?.size;
        out.push({name, kind,
          ...((typeof type === 'string' && /^[\w.+-]{1,40}\/[\w.+-]{1,60}$/.test(type)) ? {type} : {}),
          ...(Number.isSafeInteger(size) && size >= 0 ? {size} : {})});
        if (out.length === 10) break;
      }
      return out;
    };
    const msg = (m) => { const s = person(m['*sender']);
      let body = txt(m.body);
      const fallback = m.renderContentFallbackText;
      // Keep the same stored text as older reads. Views can replace this provider placeholder with the media labels.
      const usesFallback = !body && typeof fallback === 'string' && fallback && !/https?:\/\/|\/\/\S+\?/i.test(fallback);
      if (usesFallback) body = fallback;
      if (!body && (m.renderContent || []).length) body = '[attachment]';
      // Its reactions as the message carries them (no extra request): [emoji, how many, whether the owner is one of them].
      const reactions = (Array.isArray(m.reactionSummaries) ? m.reactionSummaries : []).slice(0, 20)
        .filter(r => r && typeof r.emoji === 'string' && r.emoji && Number.isSafeInteger(r.count) && r.count > 0)
        .map(r => [r.emoji, r.count, r.viewerReacted === true]);
      const files = attachments(m);
      return {urn: m.entityUrn, originToken: m.originToken || null, from: s.name, fromMe: s.me, at: m.deliveredAt,
              subject: txt(m.subject) || null, text: body, reactions, ...(files.length ? {attachments: files} : {}),
              ...(usesFallback && files.some(a => !a.name) ? {attachment_fallback: true} : {})}; };
    const seen = c => {
      const members = c['*conversationParticipants'] || [];
      const list = c['*seenReceipts'] || c.seenReceipts?.['*elements'] || c.seenReceipts?.elements || c.seenReceipts;
      return (Array.isArray(list) ? list.slice(0,300) : []).map(r => typeof r === 'string' ? byUrn[r] : r).flatMap(r => {
        if (!r) return [];
        const reader = r['*participant'] || r.participantUrn || r.participant;
        const urn = r['*message'] || r.messageUrn || r.message;
        return typeof reader === 'string' && members.includes(reader) && !reader.endsWith(meUrn) &&
          typeof urn === 'string' && urn.startsWith('urn:li:msg_message:') && Number.isSafeInteger(r.seenAt)
          ? [{urn, at: r.seenAt}] : [];
      });
    };
    const root = j => j.data?.data || j.data || {};
    const odd = (what) => Object.assign(Error(what), {code: 'odd-answer'});
    // One request's worth of a conversation's messages back to `floor`. LinkedIn's message pages start at the
    // conversation's FIRST message and go forward (nextCursor; prevCursor stays empty), so in a long thread a new reply
    // is never on the first page. The first step reads the newest messages instead, as LinkedIn's own thread view does;
    // only when even the oldest of those is inside the window does it walk the pages from the start, forward.
    // at: the previous step's {walk, cursor}, or null. Returns {messages, next: {walk, cursor} | null when done}.
    const step = async (urn, at, floor, count) => {
      if (!at?.walk) {
        const mj = await gql(P.ids.messages, '(conversationUrn:' + enc(urn) + ')'); absorb(mj);
        const messages = (mj.included || []).filter(x => /messenger\.Message$/.test(x.$type)).map(msg);
        return {messages, next: !messages.length || messages.some(m => (m.at || 0) < floor) ? null : {walk: true, cursor: null}};
      }
      const mj = await gql(P.ids.message_pages, '(conversationUrn:' + enc(urn) + ',count:' + count + (at.cursor ? ',nextCursor:' + enc(at.cursor) : '') + ')'); absorb(mj);
      const page = root(mj).messengerMessagesByConversation;
      if (!page?.metadata) throw odd('missing message paging metadata');
      const messages = (mj.included || []).filter(x => /messenger\.Message$/.test(x.$type)).map(msg);
      const cursor = page.metadata.nextCursor;
      if (!messages.length || !cursor) return {messages, next: null};  // past the newest message: an empty page
      if (cursor === at.cursor) throw odd('message cursor did not advance');
      return {messages, next: {walk: true, cursor}};
    };
    if (P.mode === 'history') {
      // Older messages, one small request per run (besides /me): a page of conversations active since P.since, or one
      // step through the first queued conversation's messages (step above). Only messages from P.since to P.until return.
      // Anything unexpected throws, so the caller stops for a day instead of trying again.
      const S = {queue: [], cursor: null, listed: false, ...(P.state || {})}, out = [];
      if (!S.queue.length) {
        if (S.listed && !S.cursor) return {messages: [], done: true, state: S};
        const cp = await gql(P.ids.conversation_pages, '(mailboxUrn:' + enc(meUrn) + ',category:INBOX,count:' + P.count + (S.cursor ? ',nextCursor:' + enc(S.cursor) : '') + ')');
        const meta = root(cp).messengerConversationsByCategory?.metadata;
        if (!meta) throw odd('missing conversation paging metadata');
        absorb(cp);
        const convs = Object.values(byUrn).filter(x => /messenger\.Conversation$/.test(x.$type));
        S.queue = convs.filter(c => (c.lastActivityAt || 0) >= P.since && !(c.categories || []).includes('SPAM'))
          .sort((a, b) => (b.lastActivityAt || 0) - (a.lastActivityAt || 0))
          .map(c => { const others = (c['*conversationParticipants'] || []).map(person).filter(p => !p.me);
            return {urn: c.entityUrn, with: c.title || others.map(p => p.name).join(', ') || '(only you)',
              headline: others.length === 1 ? (others[0].headline || null) : null, group: !!c.groupChat, categories: c.categories || []}; });
        const floor = !convs.length || convs.some(c => (c.lastActivityAt || 0) < P.since);
        if (meta.nextCursor && meta.nextCursor === S.cursor && !floor) throw odd('conversation cursor did not advance');
        S.cursor = floor ? null : (meta.nextCursor || null);
        S.listed = true;
        return {messages: [], done: !S.queue.length && !S.cursor, state: S};
      }
      const c = S.queue[0];
      const s = await step(c.urn, c, P.since, P.count);
      s.messages.filter(m => (m.at || 0) >= P.since && (m.at || 0) < P.until)
        .forEach(m => out.push({...m, conversation: c.urn, with: c.with, headline: c.headline, group: c.group, categories: c.categories}));
      if (s.next) Object.assign(c, s.next); else S.queue.shift();
      return {messages: out, done: !S.queue.length && !S.cursor, state: S};
    }
    if (P.mode === 'connections') {
      // One page of My Network > Connections, newest first, as that page loads it: name, headline and profile link.
      // No profile is opened. A security check (a redirect to a checkpoint, or no JSON) or anything unexpected throws,
      // so the caller stops for the day instead of trying again.
      const r = await fetch('/voyager/api/relationships/dash/connections?decorationId=' + P.decoration + '&count=' + P.count +
        '&q=search&sortType=RECENTLY_ADDED&start=' + P.start, {headers: h, credentials: 'include', signal: AbortSignal.timeout(12000)});
      if ((r.redirected && /\/(checkpoint|authwall|challenge)/.test(r.url)) || (r.ok && !/json/.test(r.headers.get('content-type') || '')))
        throw Object.assign(Error('security check'), {code: 'security-check'});
      if (r.status === 401) throw Object.assign(Error('signed-out'), {code: 'signed-out'});
      if (!r.ok) throw Object.assign(Error('http ' + r.status), {code: 'query-failed', status: r.status});
      const j = await r.json(), urns = j.data && j.data['*elements'];
      if (!Array.isArray(urns)) throw Object.assign(Error('missing connection elements'), {code: 'odd-answer'});
      absorb(j);
      const out = urns.map(u => byUrn[u]).filter(Boolean).map(c => {
        const p = byUrn[c.connectedMember] || byUrn[c['*connectedMemberResolutionResult']] || {};
        return {name: [txt(p.firstName), txt(p.lastName)].filter(Boolean).join(' '), headline: txt(p.headline),
                slug: p.publicIdentifier || '', member: String(p.entityUrn || c.connectedMember || '').replace('urn:li:fsd_profile:', ''),
                connected_at: c.createdAt || null}; }).filter(c => c.name && (c.slug || c.member));
      if (urns.length && !out.length) throw Object.assign(Error('connections without profiles'), {code: 'odd-answer'});
      return {connections: out, more: urns.length >= P.count};
    }
    let conversationPage, inbox = new Set();
    if (P.mode === 'sync') {
      conversationPage=await gql(P.ids.conversation_pages,'(mailboxUrn:'+enc(meUrn)+',category:INBOX,count:20'+(P.state?.cursor?',nextCursor:'+enc(P.state.cursor):'')+')');
      if (!root(conversationPage).messengerConversationsByCategory?.metadata) throw Error('missing conversation paging metadata');
      absorb(conversationPage);
      inbox = new Set((conversationPage.included || []).filter(x => /messenger\.Conversation$/.test(x.$type)).map(x => x.entityUrn));
      // A reply can land in a conversation LinkedIn files outside INBOX (an archived one keeps ARCHIVE without INBOX):
      // with a scan's first inbox page, the newest page of each of those too. Only their recent ones are read below.
      if (!P.state?.cursor) for (const cat of P.side || []) {
        try { absorb(await gql(P.ids.conversation_pages, '(mailboxUrn:' + enc(meUrn) + ',category:' + cat + ',count:20)')); }
        catch (e) { if (e.code !== 'query-failed') throw e; }  // a category LinkedIn refuses: the inbox still reads
      }
    } else absorb(await gql(P.ids.conversations, '(mailboxUrn:' + enc(meUrn) + ')'));
    let convs = Object.values(byUrn).filter(x => /messenger\.Conversation$/.test(x.$type))
      .sort((a, b) => (b.lastActivityAt || 0) - (a.lastActivityAt || 0))
      .map(c => { const others = (c['*conversationParticipants'] || []).map(person).filter(p => !p.me);
        const lastUrn = ((c.messages || {})['*elements'] || [])[0];
        return {urn: c.entityUrn, with: c.title || others.map(p => p.name).join(', ') || '(only you)',
          headline: others.length === 1 ? (others[0].headline || null) : null,
          profile: others.length === 1 && !c.groupChat ? {headline: others[0].headline || '', url: others[0].url, photo: others[0].photo} : null,
          unread: c.unreadCount || 0, read: !!c.read, lastActivityAt: c.lastActivityAt,
          categories: c.categories || [], group: !!c.groupChat,
          last: lastUrn && byUrn[lastUrn] ? msg(byUrn[lastUrn]) : null}; });
    if (P.mode === 'list') return {conversations: convs};
    if (P.mode === 'sync') {
      // One bounded page per invocation, with durable cursors supplied by SQLite.
      // Do not advance the conversation page until all its message pages commit.
      const out = [], progress={...(P.state?.progress||{})};
      // Bounded in time as well as pages: slow LinkedIn answers end the page early, never the whole read.
      const started=Date.now(), late=()=>Date.now()-started>30000;
      let budget=0, pending=false;
      for (const c of convs.filter(c => (c.lastActivityAt || 0) >= P.since && !c.categories.includes('SPAM'))) {
        if (progress[c.urn]?.done) continue;
        while (budget<5 && !(budget && late())) {
          const s=await step(c.urn,progress[c.urn],P.since,20);budget++;
          s.messages.filter(m=>(m.at||0)>=P.since).forEach(m=>out.push({...m,conversation:c.urn,with:c.with,headline:c.headline,group:c.group,categories:c.categories,unread:!c.read}));
          progress[c.urn]=s.next||{done:true};
          if(!s.next)break;
        }
        if (!progress[c.urn]?.done) {pending=true;break;}
        if(budget>=5 || late()){pending=convs.some(c=>(c.lastActivityAt||0)>=P.since&&!c.categories.includes('SPAM')&&!progress[c.urn]?.done);break;}
      }
      const cursor=root(conversationPage).messengerConversationsByCategory.metadata.nextCursor;
      // Only the inbox page decides whether its next page is needed; the other categories' older conversations don't.
      const reachedFloor=convs.some(c=>inbox.has(c.urn)&&(c.lastActivityAt||0)<P.since);
      const more=pending || (!!cursor && !reachedFloor);
      if (!pending && cursor===P.state?.cursor && more) throw Error('conversation cursor did not advance');
      const profiles=Object.fromEntries(convs.filter(c=>c.profile&&out.some(m=>m.conversation===c.urn)).map(c=>[c.urn,c.profile]));
      return {messages:out.sort((a,b)=>(a.at||0)-(b.at||0)),more,profiles,receipts:[...receipts.values()],
        state:{cursor:pending?(P.state?.cursor||null):(more?cursor:null),progress:pending?progress:{},coverage_complete:!more}};
    }
    if (P.mode === 'verify') {
      const mj = await gql(P.ids.messages, '(conversationUrn:' + enc(P.which) + ')'); absorb(mj);
      const hit = (mj.included || []).filter(x => /messenger\.Message$/.test(x.$type)).map(msg)
        .filter(m => m.fromMe && m.originToken === P.token && (m.text || '').trim() === P.text.trim());
      return {found: hit.map(m => m.urn)};
    }
    let pick = null;
    if (/^\d+$/.test(P.which)) pick = convs[Number(P.which) - 1];
    else { const q = P.which.toLowerCase(); pick = convs.find(c => c.with.toLowerCase().includes(q)); }
    if (!pick) return {error: 'no-match'};
    const mj = await gql(P.ids.messages, '(conversationUrn:' + enc(pick.urn) + ')'); absorb(mj);
    const msgs = (mj.included || []).filter(x => /messenger\.Message$/.test(x.$type)).map(msg)
      .sort((a, b) => (a.at || 0) - (b.at || 0));
    return {conversation: pick, messages: msgs};
  } catch (e) { return {error: e.code || 'failed', status: e.status || null, detail: String(e).slice(0, 200)}; }
}
"""

CATCH_UP_JS = r"""
async () => {
  const P = __PARAMS__;
  if (location.host !== 'www.linkedin.com' || document.readyState === 'loading') return {error: 'not-ready'};
  if (!/JSESSIONID=/.test(document.cookie)) return {error: 'signed-out', csrf: false};
  // The page as text, never opened in a tab: its scripts don't run, so nothing is reported seen and nothing is clicked.
  let r;
  try { r = await fetch(P.path, {credentials: 'include', signal: AbortSignal.timeout(20000)}); }
  catch (e) { return {error: 'failed', detail: String(e).slice(0, 200)}; }
  const at = new URL(r.url || P.path, location.origin).pathname;
  if (r.status === 401 || /^\/(?:login|uas|authwall|signup)(?:\/|$)/.test(at)) return {error: 'signed-out'};
  if (/^\/(?:checkpoint|challenge)(?:\/|$)/.test(at)) return {error: 'security-check'};
  if (r.status === 404 || r.status === 410) return {odd: 'gone'};
  if (!r.ok) return {error: 'query-failed', status: r.status};
  if (at.replace(/\/+$/, '') !== P.path.replace(/\/+$/, '')) return {odd: 'other-page'};  // another list may hold work anniversaries
  if (!/html/.test(r.headers.get('content-type') || '')) return {odd: 'no-page'};
  const body = await r.text(), doc = new DOMParser().parseFromString(body, 'text/html'), main = doc.querySelector('main');
  if (!main) return {odd: 'no-main'};
  const flat = s => String(s || '').replace(/\s+/g, ' ').replace(/’/g, '\'').trim(), slugOf = a => ((a.getAttribute('href') || '').match(/\/in\/([^/?#]+)/) || [])[1] || '';
  // Its pieces with a space between them: textContent glues "birthday today" to the button after it
  const pieces = n => { const w = doc.createTreeWalker(n, 4), t = []; while (w.nextNode()) if (!w.currentNode.parentElement.closest('script, style, code')) t.push(w.currentNode.data); return flat(t.join(' ')); };
  const links = [...main.querySelectorAll('a[href*="/in/"]')], cards = new Map();
  for (const a of links) { const card = a.closest('[role="listitem"], li'); if (card && !cards.has(card)) cards.set(card, a); }
  if (links.length && !cards.size) return {odd: 'no-list'};
  // "Today" and "yesterday" as the browser itself writes them in the page's language: no list of words of ours
  const lang = doc.documentElement.lang || navigator.language || 'en', words = {};
  try { const say = new Intl.RelativeTimeFormat(lang, {numeric: 'auto'}); for (const n of [0, -1]) words[n] = flat(say.format(n, 'day')).toLocaleLowerCase(lang); } catch (e) {}
  const says = (text, n) => { const w = words[n]; if (!w) return false;
    return (/[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]/.test(w) ? text.includes(w) : new RegExp('(?:^|[^\\p{L}])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?:[^\\p{L}]|$)', 'u').test(text)); };
  const items = [], shape = {cards: cards.size, strong: 0, member: 0, compose: 0, today: 0, yesterday: 0, heading_day: 0, texts: 0};
  let odd = 0;
  for (const [card, a] of cards) {
    const slugs = new Set([...card.querySelectorAll('a[href*="/in/"]')].map(slugOf));
    if (slugs.size !== 1) { odd++; continue; }  // two people on one card: whose news it is isn't said
    let slug = [...slugs][0];
    try { slug = decodeURIComponent(slug); } catch (e) {}
    const strong = card.querySelector('strong'), plain = n => String(n || '').replace(/\s+/g, ' ').trim();
    const name = plain(strong && strong.textContent) || plain(a.getAttribute('aria-label') || a.textContent);
    const member = (card.outerHTML.match(/ACoAA[\w-]{20,60}/) || [])[0] || '';
    const mine = [...card.querySelectorAll('p, span, strong')].filter(n => !n.children.length).map(n => flat(n.textContent)).filter(Boolean);
    const text = flat(name ? pieces(card).replaceAll(name, ' ') : pieces(card)).toLocaleLowerCase(lang);  // someone's name is never a day
    let day = says(text, 0) ? 0 : says(text, -1) ? -1 : null;
    if (day === null) {  // the word glued to another one, as the real page has it: a long one can't be part of something else by chance
      const raw = flat(name ? card.textContent.replaceAll(name, ' ') : card.textContent).toLocaleLowerCase(lang), glued = n => (words[n] || '').length > 4 && raw.includes(words[n]);
      day = glued(-1) ? -1 : glued(0) ? 0 : null;
    }
    if (day === null) {  // or the list is under a heading that says it
      let list = card.closest('[role="list"], ul'), before = null;
      for (let n = list; n && n !== main && !before; n = n.parentElement) before = n.previousElementSibling;
      const head = before && !before.querySelector('a[href*="/in/"]') && pieces(before).toLocaleLowerCase(lang);
      if (head && head.length < 80) { day = says(head, 0) ? 0 : says(head, -1) ? -1 : null; if (day !== null) shape.heading_day++; }
    }
    shape.strong += !!strong; shape.member += !!member; shape.compose += !!card.querySelector('a[href*="/messaging/compose"]');
    shape.today += day === 0; shape.yesterday += day === -1; shape.texts += mine.length;
    items.push({name: name.slice(0, 200), slug: slug.slice(0, 200), member, ...(P.kind === 'birthday' && day !== null ? {days_ago: day ? 1 : 0} : {})});
  }
  if (cards.size && !items.length) return {odd: 'two-on-a-card'};
  // LinkedIn's own red numbers, by its codes: whether reading takes any away (only numbers go in the log)
  const badge = {}, plain = body.replace(/\\+"/g, '"');
  for (const m of plain.matchAll(/BADGE_(MY_NETWORK|NURTURE|GROW)\b[^]{0,400}?"(?:count|badgeCount|intValue|value)":\s*"?(\d{1,4})\b/g)) badge[m[1].toLowerCase()] = Math.max(badge[m[1].toLowerCase()] || 0, +m[2]);
  return {items, shape: {...shape, skipped: odd}, badge};
}
"""

SEND_JS = r"""
async () => {
  const P = __PARAMS__;
  const timings = {};
  const timed = (key, at) => { if (P.reply) timings[key] = Math.round(performance.now() - at); };
  if (P.reply) {
    // Navigation has committed. The reply only needs this origin's cookie and fetch, not the DOM.
    if (location.origin !== 'https://www.linkedin.com' || location.pathname !== '/robots.txt')
      return {error: 'wrong-page'};
  } else if (location.host !== 'www.linkedin.com' || document.readyState === 'loading') return {error: 'not-ready'};
  const csrf = (document.cookie.match(/(?:^|;\s*)JSESSIONID="?([^";]+)/) || [])[1];
  if (!csrf) return {error: 'signed-out', csrf: false};  // nothing was asked or sent: with_cookie may try again
  const h = {'csrf-token': csrf, 'accept': 'application/vnd.linkedin.normalized+json+2.1',
             'x-restli-protocol-version': '2.0.0'};
  const checkpoint = (r) => r.redirected && /\/(checkpoint|authwall|challenge)/.test(r.url || '');
  const get = async (u) => { const r = await fetch(u, {headers: h, credentials: 'include',
      ...(P.reply ? {signal: AbortSignal.timeout(6000), cache: 'no-store'} : {})});
    if (checkpoint(r)) throw Object.assign(Error('security check'), {code: 'security-check'});
    // Only 401 means signed out; a 403 can be a checkpoint or a refused query on a signed-in browser.
    if (r.status === 401) throw Object.assign(Error('signed-out'), {code: 'signed-out'});
    if (!r.ok) throw Object.assign(Error('http ' + r.status), {code: 'query-failed', status: r.status});
    return r.json(); };
  const enc = (v) => encodeURIComponent(v).replace(/\(/g, '%28').replace(/\)/g, '%29');
  const txt = (t) => (t && typeof t === 'object') ? (t.text || '') : (t || '');
  let mailboxUrn, target;
  const lookup = performance.now();
  try {
    const me = await get('/voyager/api/me');
    mailboxUrn = String(me.data && me.data['*miniProfile'] || '').replace('fs_miniProfile', 'fsd_profile');
    if (!mailboxUrn.startsWith('urn:li:fsd_profile:')) return {error: 'signed-out', timings};
    if (P.reply) {
      // The owner already approved this exact conversation from collected evidence. The composite URN binds it to
      // the signed-in mailbox. The URN from the saved thread needs no lookup, but only a fresh /me proves identity.
      if (!P.conversation.startsWith('urn:li:msg_conversation:(' + mailboxUrn + ','))
        return {error: 'wrong-mailbox', timings};
      target = {conversationUrn: P.conversation};
    } else if (P.conversation) {
      const j = await get('/voyager/api/voyagerMessagingGraphQL/graphql?queryId=' + P.ids.messages +
        '&variables=(conversationUrn:' + enc(P.conversation) + ')');
      // Name the recipients from the conversation itself (recent list), else from who wrote in it.
      // Participant records in the message payload also include people merely mentioned or shared.
      const byUrn = {};
      [j, await get('/voyager/api/voyagerMessagingGraphQL/graphql?queryId=' + P.ids.conversations +
        '&variables=(mailboxUrn:' + enc(mailboxUrn) + ')')].forEach(r => (r.included || []).forEach(x => { byUrn[x.entityUrn] = x; }));
      const name = (pUrn) => { const p = byUrn[pUrn]; const m = p && p.participantType && (p.participantType.member || p.participantType.organization || p.participantType.custom);
        return m ? ([txt(m.firstName), txt(m.lastName)].filter(Boolean).join(' ') || txt(m.name)) : ''; };
      const conv = byUrn[P.conversation];
      const people = conv ? (conv.title ? [conv.title] : (conv['*conversationParticipants'] || []).filter(u => !u.endsWith(mailboxUrn)).map(name))
        : (j.included || []).filter(x => /messenger\.Message$/.test(x.$type) && x['*sender'] && !x['*sender'].endsWith(mailboxUrn)).map(m => name(m['*sender']));
      target = {conversationUrn: P.conversation, name: [...new Set(people.filter(Boolean))].join(', ') || 'this conversation'};
    } else if (P.profile) {
      const j = await get('/voyager/api/identity/dash/profiles?q=memberIdentity&memberIdentity=' + enc(P.profile));
      const p = (j.included || []).find(x => /fsd_profile:/.test(x.entityUrn || '')
        && (String(x.publicIdentifier || '').toLowerCase() === P.profile.toLowerCase() || x.entityUrn === 'urn:li:fsd_profile:' + P.profile));  // or their id
      if (!p) return {error: 'no-match'};
      target = {slug: p.publicIdentifier, recipientUrn: p.entityUrn, name: [txt(p.firstName), txt(p.lastName)].filter(Boolean).join(' '),
                headline: txt(p.headline) || null};
    } else {
      const byUrn = {};
      (await get('/voyager/api/voyagerMessagingGraphQL/graphql?queryId=' + P.ids.conversations +
        '&variables=(mailboxUrn:' + enc(mailboxUrn) + ')')).included.forEach(x => { byUrn[x.entityUrn] = x; });
      const name = (pUrn) => { const p = byUrn[pUrn]; const m = p && p.participantType && (p.participantType.member || p.participantType.organization || p.participantType.custom);
        return m ? ([txt(m.firstName), txt(m.lastName)].filter(Boolean).join(' ') || txt(m.name)) : ''; };
      const convs = Object.values(byUrn).filter(x => /messenger\.Conversation$/.test(x.$type))
        .sort((a, b) => (b.lastActivityAt || 0) - (a.lastActivityAt || 0))
        .map(c => ({urn: c.entityUrn, with: c.title || (c['*conversationParticipants'] || [])
          .filter(u => !u.endsWith(mailboxUrn)).map(name).join(', ')}));
      let hits;
      if (/^\d+$/.test(P.which)) hits = convs[Number(P.which) - 1] ? [convs[Number(P.which) - 1]] : [];
      else { const q = P.which.toLowerCase(); hits = convs.filter(c => c.with.toLowerCase().includes(q)); }
      if (!hits.length) return {error: 'no-match'};
      if (hits.length > 1) return {error: 'ambiguous', options: hits.map(c => c.with)};
      target = {conversationUrn: hits[0].urn, name: hits[0].with};
    }
  } catch (e) { return {error: e.code || 'failed', status: e.status || null, detail: String(e).slice(0, 200), timings}; }
  finally { timed('identity_ms', lookup); }
  if (!P.send) return {preview: target};
  const tracking = String.fromCharCode(...crypto.getRandomValues(new Uint8Array(16)));
  const message = {body: {attributes: [], text: P.text}, renderContentUnions: [], originToken: P.token};
  if (target.conversationUrn) message.conversationUrn = target.conversationUrn;
  const body = {message, mailboxUrn, trackingId: tracking, dedupeByClientGeneratedToken: false};
  if (target.recipientUrn) body.hostRecipientUrns = [target.recipientUrn];
  let r;
  const posted = performance.now();
  try {
    r = await fetch('/voyager/api/voyagerMessagingDashMessengerMessages?action=createMessage',
      {method: 'POST', headers: {...h, 'content-type': 'text/plain;charset=UTF-8'}, credentials: 'include',
       ...(P.reply ? {signal: AbortSignal.timeout(8000), redirect: 'error'} : {}),
       body: JSON.stringify(body)});
    const measured = P.reply ? {timings} : {};
    // A security check in the middle: whether it went is unknown, it is never sent again, and the caller stops.
    if (checkpoint(r)) return {sent: 'uncertain', error: 'security-check', target, ...measured};
    const t = await r.text();
    // Signed out or too many: about the account, not this person, so whoever sends in a row stops (as INVITE_JS says it).
    const account = P.reply ? null : r.status === 401 ? 'signed-out' : r.status === 429 ? 'limit' : null;
    if (!r.ok) return {sent: r.status >= 500 ? 'uncertain' : 'failed', status: r.status, ...(account ? {error: account} : {}), target, detail: t.slice(0, 300), ...measured};
    const urn = (t.match(/urn:li:msg_message:[^"]+/) || [])[0] || null;
    if (!urn) return {sent: 'uncertain', ...(P.reply ? {} : {target}), ...measured};  // a page, or no message in the answer: verify by origin token; never post again
    const conv = (t.match(/urn:li:msg_conversation:[^"]+/) || [])[0] || target.conversationUrn || null;
    return {sent: 'sent', status: r.status, target, messageUrn: urn, conversationUrn: conv, ...measured};
  } catch (e) { return {sent: 'uncertain', target, detail: String(e).slice(0, 200), ...(P.reply ? {timings} : {})}; }
  finally { timed('post_ms', posted); }
}
"""

# One reaction on one message, as LinkedIn's own messaging client sends it (voyager-web messenger: react() and unreact()
# post {messageUrn, emoji} to messengerMessages?action=reactWithEmoji / unreactWithEmoji with its usual headers and
# accept application/json). Each emoji is the viewer's own and separate, up to 20 different ones a message. Same
# checks as a reply: the neutral tab, a fresh /me, and the conversation and message both in the signed-in mailbox.
REACT_JS = r"""
async () => {
  const P = __PARAMS__;
  if (location.origin !== 'https://www.linkedin.com' || location.pathname !== '/robots.txt') return {error: 'wrong-page'};
  const csrf = (document.cookie.match(/(?:^|;\s*)JSESSIONID="?([^";]+)/) || [])[1];
  if (!csrf) return {error: 'signed-out', csrf: false};  // nothing was asked or sent: with_cookie may try again
  const h = {'csrf-token': csrf, 'x-restli-protocol-version': '2.0.0', 'accept': 'application/json'};
  try {
    const r = await fetch('/voyager/api/me', {headers: {...h, accept: 'application/vnd.linkedin.normalized+json+2.1'},
      credentials: 'include', signal: AbortSignal.timeout(6000), cache: 'no-store'});
    if (r.status === 401) return {error: 'signed-out'};
    if (!r.ok) return {error: 'query-failed', status: r.status};
    const me = await r.json();
    const mailbox = String(me.data && me.data['*miniProfile'] || '').replace('fs_miniProfile', 'fsd_profile');
    if (!mailbox.startsWith('urn:li:fsd_profile:')) return {error: 'signed-out'};
    if (!P.conversation.startsWith('urn:li:msg_conversation:(' + mailbox + ',') || !P.message.startsWith('urn:li:msg_message:(' + mailbox + ','))
      return {error: 'wrong-mailbox'};
  } catch (e) { return {error: 'query-failed'}; }
  try {
    const r = await fetch('/voyager/api/voyagerMessagingDashMessengerMessages?action=' + (P.remove ? 'unreactWithEmoji' : 'reactWithEmoji'),
      {method: 'POST', headers: {...h, 'content-type': 'text/plain;charset=UTF-8'}, credentials: 'include',
       signal: AbortSignal.timeout(8000), redirect: 'error', body: JSON.stringify({messageUrn: P.message, emoji: P.emoji})});
    if (r.ok && !/text\/html/i.test(r.headers.get('content-type') || '')) return {sent: 'sent', status: r.status};
    return {sent: r.ok || r.status >= 500 ? 'uncertain' : 'failed', status: r.status};
  } catch (e) { return {sent: 'uncertain'}; }
}
"""

# A connection request, as LinkedIn's own "Connect" button sends it (the profile's member URN, an optional note).
INVITE_URL = ('/voyager/api/voyagerRelationshipsDashMemberRelationships?action=verifyQuotaAndCreateV2'
              '&decorationId=com.linkedin.voyager.dash.deco.relationships.InvitationCreationResultWithInvitee-2')
NOTE_MAX = 200  # LinkedIn's limit on a note for accounts without Premium

INVITE_JS = r"""
async () => {
  const P = __PARAMS__;
  if (location.host !== 'www.linkedin.com' || document.readyState === 'loading') return {error: 'not-ready'};
  const csrf = (document.cookie.match(/JSESSIONID="?([^";]+)/) || [])[1];
  if (!csrf) return {error: 'signed-out', csrf: false};  // nothing was asked or sent: with_cookie may try again
  const h = {'csrf-token': csrf, 'accept': 'application/vnd.linkedin.normalized+json+2.1',
             'x-restli-protocol-version': '2.0.0'};
  const checkpoint = (r) => r.redirected && /\/(checkpoint|authwall|challenge)/.test(r.url || '');
  const get = async (u) => { const r = await fetch(u, {headers: h, credentials: 'include', signal: AbortSignal.timeout(12000)});
    if (checkpoint(r)) throw Object.assign(Error('security check'), {code: 'security-check'});
    if (r.status === 401) throw Object.assign(Error('signed-out'), {code: 'signed-out'});
    if (!r.ok) throw Object.assign(Error('http ' + r.status), {code: 'query-failed', status: r.status});
    return r.json(); };
  const enc = (v) => encodeURIComponent(v).replace(/\(/g, '%28').replace(/\)/g, '%29');
  const txt = (t) => (t && typeof t === 'object') ? (t.text || '') : (t || '');
  let target;
  try {
    const me = await get('/voyager/api/me');
    if (!String(me.data && me.data['*miniProfile'] || '').startsWith('urn:li:fs_miniProfile:')) return {error: 'signed-out'};
    const j = await get('/voyager/api/identity/dash/profiles?q=memberIdentity&memberIdentity=' + enc(P.profile));
    const p = (j.included || []).find(x => /fsd_profile:/.test(x.entityUrn || '')
        && (String(x.publicIdentifier || '').toLowerCase() === P.profile.toLowerCase() || x.entityUrn === 'urn:li:fsd_profile:' + P.profile));  // or their id
    if (!p) return {error: 'no-match'};
    // The profile doesn't say whether they are connected or a request is waiting: their relationship does. In this form of
    // the answer a connection or an invitation is a reference ('*connection'). An answer that says neither is no "not connected".
    const rel = await get('/voyager/api/voyagerRelationshipsDashMemberRelationships/' + enc(p.entityUrn.replace('fsd_profile', 'fsd_memberRelationship')));
    const u = (rel.data && rel.data.memberRelationshipUnion) || {};
    const i = (u.noConnection && u.noConnection.invitationUnion) || {};
    const relationship = u['*connection'] || u.connection ? 'connected' : i['*invitation'] || i.invitation ? 'invited' : null;
    if (!relationship && !u.noConnection) throw Object.assign(Error('no relationship in the answer'), {code: 'odd-answer'});
    target = {slug: p.publicIdentifier, member: p.entityUrn, first: txt(p.firstName), name: [txt(p.firstName), txt(p.lastName)].filter(Boolean).join(' '),
              headline: txt(p.headline) || null, relationship};
  } catch (e) { return {error: e.code || 'failed', status: e.status || null, detail: String(e).slice(0, 200)}; }
  if (!P.send) return {preview: target};
  if (target.relationship) return {sent: 'skipped', reason: 'already-' + target.relationship, target};
  const body = {invitee: {inviteeUnion: {memberProfile: target.member}}};
  if (P.note) body.customMessage = P.note;
  let r;
  try {
    r = await fetch(P.url, {method: 'POST', headers: {...h, 'content-type': 'application/json; charset=UTF-8'},
                            credentials: 'include', body: JSON.stringify(body)});
  } catch (e) { return {sent: 'uncertain', target, detail: String(e).slice(0, 200)}; }
  // A security check in the middle: whether it went is unknown, and the caller stops.
  if (checkpoint(r)) return {sent: 'uncertain', error: 'security-check', target};
  const t = await r.text();
  if (r.ok && /^\s*</.test(t)) return {sent: 'uncertain', status: r.status, target};  // a page, not LinkedIn's answer
  if (r.ok) return {sent: 'sent', status: r.status, target, invitation: (t.match(/urn:li:(?:fsd_)?invitation:[^"]+/) || [])[0] || null};
  if (r.status >= 500) return {sent: 'uncertain', status: r.status, target, detail: t.slice(0, 300)};
  // A refusal: nothing went out. Some refusals say it was never needed.
  if (/CANT_RESEND_YET|already.{0,20}invit/i.test(t)) return {sent: 'skipped', reason: 'already-invited', status: r.status, target};
  if (/ALREADY_CONNECTED|already.{0,20}connect/i.test(t)) return {sent: 'skipped', reason: 'already-connected', status: r.status, target};
  return {sent: 'failed', status: r.status, error: r.status === 401 ? 'signed-out' : r.status === 429 || /LIMIT/.test(t) ? 'limit' : null,
          target, detail: t.slice(0, 300)};
}
"""

DISCOVER_JS = r"""
() => { const out = {};
  performance.getEntriesByType('resource').forEach(e => { try { const id = new URL(e.name).searchParams.get('queryId') || '';
    if (id.startsWith('messengerConversations.')) out.conversations = id;
    if (id.startsWith('messengerMessages.')) out.messages = id; } catch (_) {} });
  return out; }
"""


# Where the tab is now, and whether the session cookie every script needs is there.
WHERE_JS = r"""
() => ({host: location.host, path: location.pathname, csrf: /(?:^|;\s*)JSESSIONID="?[^";]/.test(document.cookie)})
"""
SIGN_IN_PAGE = re.compile(r'/(?:$|(?:login|uas/login|authwall|signup|checkpoint/(?:lg|rm))(?:/|$))')
CHECKPOINT_PAGE = re.compile(r'/(?:checkpoint|challenge)(?:/|$)')


class Fail(Exception):
    def __init__(self, text, kind='', status=None):
        super().__init__(text)
        self.kind, self.status = kind, status


STEP = 'start'  # how far this run is, for a failure's last line (failed_line)


def at_step(name):
    global STEP
    STEP = name


def failed_line(error):
    """A failed run's last line on stderr: the step it was at and the class of the error (and LinkedIn's HTTP status). Never
    the error's own words, which may quote a message, a name or a link: this line may go in a log."""
    kind = re.sub(r'[^a-z0-9_-]', '', str(getattr(error, 'kind', '') or type(error).__name__).lower())[:40] or 'error'
    status = getattr(error, 'status', None)
    return f'linkedin-inbox-failed step={STEP} class={kind}' + (f' status={status}' if type(status) is int and 100 <= status <= 599 else '')


class Busy(Fail):
    pass


def oc(*args, timeout=120):
    if os.environ.get('THE_MACHINE_OPENCLAW_USE'):  # The Machine counts what it still starts of OpenClaw's (machine/openclaw_use.py)
        with contextlib.suppress(OSError), open(os.environ['THE_MACHINE_OPENCLAW_USE'], 'a', encoding='utf-8') as out:
            out.write(f'{time.strftime("%Y-%m-%d")} integrations/linkedin_inbox.py:oc\n')
    r = subprocess.run(['openclaw', 'browser', '--browser-profile', PROFILE, *args],
                       capture_output=True, text=True, timeout=timeout)
    if r.returncode:
        detail = (r.stderr or r.stdout).strip()
        if args[0] == 'evaluate' and re.search(r'(?:^|: )(?:page|target|(?:the browser )?tab) crashed\.?$', detail, re.I | re.M):
            raise browser_cdp.TargetCrashed('the browser tab crashed')
        raise Fail('browser command failed: ' + detail[:300])
    return r.stdout


def evaluate(label, js, timeout_ms=90000, *, cdp=None, write=False):
    """write: the script sends something. A page that changed under it may have sent it, so that is never 'not-ready', which reads as not sent."""
    browser = CDP if cdp is None else cdp
    if browser:
        try:
            res = browser_cdp.evaluate(browser, label, js, timeout_ms)
        except browser_cdp.TargetCrashed:
            raise
        except browser_cdp.CdpError as e:
            if cdp is None and not write and 'context' in str(e):  # only read/preview paths can safely try again
                return {'error': 'not-ready'}
            raise Fail('browser command failed: ' + str(e)) from None
        if not isinstance(res, dict):
            raise Fail('unexpected browser output: ' + str(res)[:200])
        return res
    out = oc('evaluate', '--target-id', label, '--timeout-ms', str(timeout_ms), '--fn', js,
             timeout=timeout_ms // 1000 + 30)
    start = out.find('{') if out.lstrip().startswith('{') else out.find('\n{') + 1
    try:
        return json.loads(out[start:])
    except ValueError:
        raise Fail('unexpected browser output: ' + out.strip()[:200])


def navigate(label, url, *, cdp=None):
    browser = CDP if cdp is None else cdp
    if browser:
        browser_cdp.navigate(browser, label, url, timeout=15)
    else:
        oc('navigate', '--target-id', label, url, timeout=30)


def wait_for_page(label, seconds, there, *, cdp=None):
    """Where the tab is (WHERE_JS) once there(where) says so, else the last place seen when the time is up."""
    end, where = time.monotonic() + seconds, {}
    while True:
        try:
            where = evaluate(label, WHERE_JS, 5000, cdp=cdp)
        except browser_cdp.TargetCrashed:
            raise
        except Fail:  # between two pages: no page to ask
            pass
        if there(where) or time.monotonic() >= end:
            return where
        time.sleep(.25)


def bring_cookie_back(label, *, cdp=None):
    """JSESSIONID ends with the browser while the sign-in (li_at) stays, and the neutral page never sets it again: the
    feed does. Opens it once in our own tab and goes back. None when the cookie is there, else what is wrong."""
    def feed(where):
        return where.get('host') == 'www.linkedin.com' and where.get('path') not in (None, '/robots.txt')

    def problem(where):  # signed out, LinkedIn sets the cookie too, on its sign-in page: the page goes first
        path = where['path'] if feed(where) else ''
        return 'signed-out' if SIGN_IN_PAGE.match(path) else 'security-check' if CHECKPOINT_PAGE.match(path) else None

    at_step('cookie')
    navigate(label, FEED_URL, cdp=cdp)
    where = wait_for_page(label, FEED_SECONDS, lambda at: feed(at) and (at.get('csrf') or problem(at)), cdp=cdp)
    if not feed(where):
        raise Fail('LinkedIn did not answer in time')
    if problem(where) or not where.get('csrf'):
        return problem(where) or 'signed-out'
    navigate(label, NEUTRAL_URL, cdp=cdp)
    if wait_for_page(label, BACK_SECONDS, lambda at: at.get('path') == '/robots.txt', cdp=cdp).get('path') != '/robots.txt':
        raise Fail('LinkedIn did not answer in time')
    return None


def with_cookie(label, script, *, cdp=None):
    """Run script() (one of ours, in this tab). When it found no session cookie it asked and sent nothing, so the cookie
    is brought back and it runs once more; any other answer or error stands. Never a third time."""
    res = script()
    if res.get('csrf') is not False:
        return res
    try:
        problem = bring_cookie_back(label, cdp=cdp)
    except (Fail, browser_cdp.CdpError, OSError, ValueError, subprocess.SubprocessError) as e:
        return {'error': 'browser', 'detail': str(e)[:200]}
    return {'error': problem} if problem else script()


def lease(action):
    args = ['python3', str(LEASE), action, '--owner', OWNER] + ([] if action == 'release' else ['--minutes', '10'])
    return subprocess.run(args, capture_output=True, text=True, timeout=30)


# per browser profile: each holds its own tabs (a second account reads in a browser of its own)
OPEN_TABS = Path(os.environ.get('XDG_CACHE_HOME') or Path.home() / '.cache') / 'the-machine' / ('linkedin-inbox-tabs' + ('' if PROFILE == 'openclaw' else '-' + PROFILE))


def tab_ids():
    try:
        if CDP:
            return browser_cdp.tab_ids(CDP)
        return set(re.findall(r'^\s*id:\s*(\S+)', oc('tabs', timeout=90), re.M))
    except Exception:
        return None


def remember_tab(target, opened, ledger=None):
    ledger = ledger or OPEN_TABS
    ids = set(ledger.read_text().split()) if ledger.exists() else set()
    ids = ids | {target} if opened else ids - {target}
    ledger.parent.mkdir(parents=True, exist_ok=True)
    ledger.write_text('\n'.join(sorted(ids)))


def close_tab(target, ledger=None, *, cdp=None, timeout=30):
    cdp = CDP if cdp is None else cdp
    try:
        browser_cdp.close_tab(cdp, target, timeout=timeout) if cdp else oc('close', target, timeout=90)
    except Exception as e:  # never leave our tab behind silently
        print('warning: could not close tab ' + target + ': ' + str(e), file=sys.stderr)
        return False
    remember_tab(target, False, ledger)
    return True


def tab_inventory(*, cdp=None, timeout=60):
    cdp = CDP if cdp is None else cdp
    if cdp:
        rows = browser_cdp._http(cdp, '/json/list', timeout=timeout)
        if not isinstance(rows, list):
            raise browser_cdp.CdpError('unexpected tab inventory')
        return rows
    result = json.loads(oc('--json', 'tabs', timeout=90))
    return result.get('tabs', []) if isinstance(result, dict) else result


def recover_tab(marker, rows=None, *, cdp=None):
    # Inventory differences also include tabs opened by unrelated concurrent jobs.
    # Only our persisted unique marker establishes ownership after a lost receipt.
    tag = marker[marker.index('#'):]
    for row in tab_inventory(cdp=cdp) if rows is None else rows:
        if (row.get('url') or '').endswith(tag):
            return row.get('targetId') or row.get('id')
    return None


def open_tab(label, url, ledger=None, *, cdp=None, rows=None, timeout=None):
    cdp = CDP if cdp is None else cdp
    # The unique fragment marks the tab as ours if its receipt is lost. OpenClaw's gateway only
    # opens http(s) pages (about:blank#... is refused), so it rides on the real page's address there.
    tag = '#the-machine-' + uuid.uuid4().hex
    marker = 'about:blank' + tag if cdp else url.split('#')[0] + tag
    remember_tab('pending:' + marker, True, ledger)
    target = None
    try:
        if cdp:  # behind the tab in front: someone signing in there keeps their page (and their typing)
            target = browser_cdp.open_background_tab(cdp, marker, rows=rows, timeout=timeout)
        else:
            receipt = json.loads(oc('--json', 'open', '--label', label, marker))
            target = receipt.get('targetId') or recover_tab(marker, cdp=cdp)
        if not target:
            raise Fail('The new browser tab has no verified receipt')
        remember_tab(target, True, ledger)
        remember_tab('pending:' + marker, False, ledger)
        if cdp:
            if ledger:
                browser_cdp.navigate(cdp, target, url, timeout=15, wait_for_commit=True)
            else:
                browser_cdp.navigate(cdp, target, url)
        return target
    except Exception:
        if target:
            close_tab(target, ledger, cdp=cdp, timeout=timeout or 30)
        else:
            try:
                target = recover_tab(marker, tab_inventory(cdp=cdp, timeout=timeout or 60))
                if target and close_tab(target, ledger, cdp=cdp, timeout=timeout or 30):
                    remember_tab('pending:' + marker, False, ledger)
            except Exception:
                pass  # retain the exact marker for the next run; never guess ownership
        raise


def tab_guard(ledger=None):
    ledger = ledger or OPEN_TABS
    ledger.parent.mkdir(parents=True, exist_ok=True)
    handle = ledger.with_suffix('.lock').open('a')
    try:
        portable.lock(handle, blocking=False)
    except BlockingIOError:
        handle.close()
        raise Busy('The LinkedIn browser is busy with another run') from None
    return handle


def clean_stopped_tabs():
    for target in (OPEN_TABS.read_text().split() if OPEN_TABS.exists() else []):
        if target.startswith('pending:'):
            found = recover_tab(target[len('pending:'):])
            if not found or close_tab(found):
                remember_tab(target, False)
        elif not close_tab(target) and target not in (tab_ids() or {target}):
            remember_tab(target, False)


def with_tab(url, fn):
    at_step('lease')
    guard = tab_guard()
    target, claimed = None, False
    try:
        claim = lease('claim')
        if claim.returncode == 3:
            raise Fail('the OpenClaw browser is busy (' + lease('status').stdout.strip() + '); try again later')
        if claim.returncode:
            raise Fail('could not claim the browser lease: ' + (claim.stderr or claim.stdout).strip()[:200])
        claimed = True
        at_step('old-tabs')
        clean_stopped_tabs()
        at_step('open-tab')
        target = open_tab('linkedin-inbox-' + uuid.uuid4().hex[:6], url)
        at_step('page')
        done = fn(target)
        at_step('answer')
        return done
    finally:
        try:
            if target:
                close_tab(target)
            if claimed:
                lease('release')
        finally:
            guard.close()


def ms(since):
    return round((time.monotonic() - since) * 1000)


def reply_ledger():
    browser = '-' + uuid.uuid5(uuid.NAMESPACE_URL, CDP).hex[:12] if CDP else ''
    return OPEN_TABS.with_name(OPEN_TABS.name + '-replies' + browser)


def managed_reply_cdp():
    # Resolve only the local managed profile. Leave policies and ambiguous config to the gateway.
    address = os.environ.get('LINKEDIN_INBOX_REPLY_CDP', '')
    if PROFILE != 'openclaw' or os.environ.get('OPENCLAW_PROFILE'):
        return ''
    state = Path(os.environ.get('OPENCLAW_STATE_DIR') or Path.home() / '.openclaw').expanduser()
    path = Path(os.environ.get('OPENCLAW_CONFIG_PATH') or state / 'openclaw.json').expanduser()
    try:
        oc_config = json.loads(path.read_text())
        browser = oc_config.get('browser', {})
        profiles = browser.get('profiles', {})
        profile = profiles.get(PROFILE, {})
        gateway = oc_config.get('gateway', {})
        env = oc_config.get('env', {})
        if (any('$include' in part for part in (oc_config, browser, profiles, profile, gateway, env, env.get('vars', {})))
                or gateway.get('mode') == 'remote'
                or not all(browser.get(k, True) is True for k in ('enabled', 'evaluateEnabled'))
                or 'ssrfPolicy' in browser or browser.get('cdpUrl') or profile.get('cdpUrl')
                or browser.get('attachOnly') or profile.get('attachOnly')
                or profile.get('driver', 'openclaw') != 'openclaw' or profile.get('engine', 'chromium') != 'chromium'):
            return ''
        port = profile.get('cdpPort')
        if PROFILE not in profiles:
            # OpenClaw's implicit profile uses the first CDP port: gateway port + 2 (control) + 9.
            # Custom config-supplied environment can change the effective port; leave that to OpenClaw.
            if 'OPENCLAW_GATEWAY_PORT' in env or 'OPENCLAW_GATEWAY_PORT' in env.get('vars', {}):
                return ''
            override = os.environ.get('OPENCLAW_GATEWAY_PORT')
            gateway_port = int(override) if override else gateway.get('port', 18789)
            if type(gateway_port) is not int or not 0 < gateway_port <= 65535 - 110:
                return ''
            port = gateway_port + 11
        if type(port) is not int or not 0 < port < 65536:
            return ''
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return ''
    if not address:
        return f'http://127.0.0.1:{port}'
    match = re.fullmatch(r'http://(?:127\.0\.0\.1|localhost):(\d{1,5})/?', address)
    return address if match and int(match[1]) == port else ''


def is_neutral_tab(row, target):
    return ((row.get('targetId') or row.get('id')) == target
            and (row.get('url') or '').split('#')[0] == NEUTRAL_URL)


def probe_reply_tab(cdp, target):
    # No inventory: look only at the native target owned by this reply ledger, before recording intent.
    try:
        with browser_cdp.Session(cdp, target, timeout=2) as session:
            info = session.call('Target.getTargetInfo').get('targetInfo') or {}
        return info.get('type') == 'page' and is_neutral_tab(info, target)
    except (OSError, ValueError, browser_cdp.CdpError):
        return False  # no write was attempted; the configured browser route may still work


@contextmanager
def reply_tab(timing):
    """One owned neutral tab per profile, separate from readers and safe to leave warm in the managed browser.
    Both lanes take the usual shared lease. A reader never holds the reply tab's lock or controls its lifetime."""
    ledger = reply_ledger()
    start = time.monotonic()
    with tab_guard(ledger):
        claim = lease('claim')
        timing['lease_ms'] = ms(start)
        if claim.returncode == 3:
            raise Busy('the OpenClaw browser is busy; try again soon')
        if claim.returncode:
            raise Fail('could not claim the browser lease')
        try:
            start = time.monotonic()
            target, cdp, rows = None, CDP, None
            saved = ledger.read_text().split() if ledger.exists() else []
            direct = cdp or managed_reply_cdp()
            if (direct and len(saved) == 1 and not saved[0].startswith('pending:')
                    and probe_reply_tab(direct, saved[0])):
                target, cdp = saved[0], direct
            elif direct and not CDP:
                # A running managed browser can also open its cold reply tab directly. If it isn't up,
                # leave startup to the gateway. Decide before recording intent or attempting a write.
                try:
                    rows = tab_inventory(cdp=direct, timeout=2)
                    cdp = direct
                except (OSError, ValueError, browser_cdp.CdpError):
                    pass
            if saved and not target:
                if rows is None:
                    rows = tab_inventory(cdp=cdp)
                for entry in (i for i in saved if not i.startswith('pending:')):
                    if any(is_neutral_tab(row, entry) for row in rows):
                        target = entry
                    else:
                        remember_tab(entry, False, ledger)
                for entry in (i for i in saved if i.startswith('pending:')):
                    # An interrupted open may have persisted both its target ID and its marker.
                    found = recover_tab(entry.removeprefix('pending:'), rows)
                    if not found or found == target or close_tab(found, ledger, cdp=cdp):
                        remember_tab(entry, False, ledger)
            timing['reused_tab'] = int(target is not None)
            if not target:
                managed = cdp and not CDP
                try:
                    target = open_tab('linkedin-replies', NEUTRAL_URL, ledger, cdp=cdp, rows=rows,
                                      timeout=2 if managed else None)
                except (OSError, ValueError, browser_cdp.CdpError, Fail):
                    if not managed:
                        raise
                    # Inventory can succeed even if opening or navigating fails. The managed profile
                    # can still use the gateway; an account's own endpoint must never switch browsers.
                    cdp = ''
                    target = open_tab('linkedin-replies', NEUTRAL_URL, ledger, cdp=cdp)
            timing['tab_ms'] = ms(start)
            yield target, cdp
        finally:
            start = time.monotonic()
            # A late release cannot change an already recorded provider outcome.
            try:
                lease('release')
            except (OSError, subprocess.SubprocessError):
                pass  # the shared lease expires
            timing['release_ms'] = ms(start)


def load_ids():
    ids = dict(DEFAULT_IDS)
    try:
        ids.update({k: v for k, v in json.loads(IDS_FILE.read_text()).items() if k in ids and v})
    except (OSError, ValueError):
        pass
    return ids


def run(mode, which='', since=0, text='', **extra):
    params = {'mode': mode, 'which': which, 'since': since, 'text': text, 'ids': load_ids(), **extra}
    return checked(with_tab(NEUTRAL_URL, lambda label: evaluate_when_ready(label, JS.replace('__PARAMS__', json.dumps(params)))), which)


def checked(res, which=''):
    err = res.get('error')
    if err == 'signed-out':
        raise Fail('LinkedIn is signed out in the OpenClaw browser; sign in there once and retry')
    if err == 'no-match':
        raise Fail('no conversation matches "' + which + '" (run `linkedin-inbox list`)')
    if err == 'security-check':
        raise Fail('LinkedIn asked for a security check; finish it in the OpenClaw browser')
    if err == 'odd-answer':
        raise Fail('LinkedIn answered in an unexpected shape: ' + str(res.get('detail') or '')[:120], err)
    if err == 'query-failed':
        raise Fail('LinkedIn rejected the query (HTTP ' + str(res.get('status')) + '); its internal ids may have '
                   'changed: run `linkedin-inbox discover` and retry', err, res.get('status'))
    if err:
        raise Fail('LinkedIn read failed: ' + str(res.get('detail') or err), err, res.get('status'))
    return res


def evaluate_when_ready(label, js, timeout_ms=90000, pause=1):
    return with_cookie(label, lambda: evaluate_loaded(label, js, timeout_ms, pause))


def evaluate_loaded(label, js, timeout_ms, pause):
    # `open` can return before the tab has committed to linkedin.com; the script reports that.
    for _ in range(10):
        res = evaluate(label, js) if timeout_ms==90000 else evaluate(label, js, timeout_ms)
        if res.get('error') != 'not-ready':
            return res
        time.sleep(pause)
    raise Fail('the LinkedIn tab did not load in time; try again')


def when(ms):
    import timeutil
    if not ms:
        return ''
    tz = browser_cdp.owner_tz()
    d = datetime.fromtimestamp(ms / 1000).astimezone(tz)
    now = timeutil.clock(None).astimezone(tz)
    if d.date() == now.date():
        return d.strftime('%H:%M')
    if (now.date() - d.date()).days < 7:
        return d.strftime('%a %H:%M')
    return d.strftime('%Y-%m-%d')


def one_line(s, n):
    s = ' '.join((s or '').split())
    return s if len(s) <= n else s[:n - 1] + '…'


def cmd_list(a):
    convs = run('list')['conversations']
    for i, c in enumerate(convs, 1):
        c['n'] = i
    if a.unread:
        convs = [c for c in convs if c['unread'] or not c['read']]
    convs = convs[:a.limit]
    if a.json:
        print(json.dumps(convs, ensure_ascii=False, indent=1))
        return
    if not convs:
        print('No unread LinkedIn messages.' if a.unread else 'No LinkedIn conversations.')
        return
    for c in convs:
        mark = '●' if (c['unread'] or not c['read']) else ' '
        last = c['last'] or {}
        who = 'You: ' if last.get('fromMe') else ''
        other = '' if 'PRIMARY_INBOX' in c['categories'] or 'INBOX' in c['categories'] else ' [' + '/'.join(c['categories']).lower() + ']'
        print(f"{c['n']:>2} {mark} {c['with']}{other}  ·  {when(c['lastActivityAt'])}")
        print('      ' + one_line(who + (last.get('text') or ''), 110))


def cmd_show(a):
    res = run('show', a.which)
    c, msgs = res['conversation'], res['messages'][-a.limit:]
    if a.json:
        print(json.dumps({'with': c['with'], 'headline': c['headline'], 'messages': msgs}, ensure_ascii=False, indent=1))
        return
    print(c['with'] + (' · ' + c['headline'] if c.get('headline') else ''))
    print()
    for m in msgs:
        print(('You' if m['fromMe'] else m['from']) + '  ·  ' + when(m['at']))
        if m.get('subject'):
            print('Subject: ' + m['subject'])
        print((m['text'] or '').strip())
        print()


def log_send(entry):
    import timeutil
    SENDS_LOG.parent.mkdir(parents=True, exist_ok=True)
    with SENDS_LOG.open('a') as f:
        f.write(json.dumps({'at': timeutil.clock(None).astimezone().isoformat(timespec='seconds'), **entry}, ensure_ascii=False) + '\n')
        f.flush()
        os.fsync(f.fileno())


def send_entries():
    entries, damaged = [], False
    try:
        for line in SENDS_LOG.read_text().split('\n'):  # only newlines: a text may hold other line separators
            if not line.strip(): continue
            try:
                entry=json.loads(line)
                if not isinstance(entry,dict): raise ValueError('not an object')
                entries.append(entry)
            except ValueError: damaged=True
    except OSError: damaged=True
    return entries, damaged


def token_hash(token):
    """A send id as a forgotten entry keeps it: salted, so the log can't be matched against ids from elsewhere."""
    import hashlib, secrets
    salt_file = SENDS_LOG.parent / 'sends.salt'
    if not salt_file.exists():
        SENDS_LOG.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        try:
            fd = os.open(salt_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, 'w') as f:
                f.write(secrets.token_hex(32))
        except FileExistsError:
            pass
    return hashlib.sha256((salt_file.read_text().strip() + '\n' + str(token)).encode()).hexdigest()


def entries_of(entries, token):
    """The log entries of this send id, forgotten ones (only their salted id left) included."""
    hashed = token_hash(token) if any('token_sha' in e for e in entries) else None
    return [e for e in entries if e.get('token') == token or (hashed and e.get('token_sha') == hashed)]


def prior_send(token, again=False):
    # again: the owner sends an unclear one once more; only one that surely went still stops it
    entries, damaged=send_entries()
    resolved = False
    for e in reversed(entries_of(entries, token)):
        if e.get('result') in ('reply-not-written', 'failed'):
            resolved = True  # not written, or refused by LinkedIn: nothing went, so the owner's new approval can try again
        elif e.get('result') == 'intent' and resolved:
            resolved = False
            continue
        if e.get('result') == 'sent' or not again and e.get('result') in ('uncertain', 'intent'):
            return e
    if damaged and SENDS_LOG.exists():
        raise Fail('send history is unreadable or damaged; reconcile it before sending')
    return None


def cmd_receipt(a):
    # JSON: what the send log knows of this send id, without the browser: sent, uncertain (never send it again) or null
    known = prior_send(a.token) or {}
    result = known.get('result')
    print(json.dumps({'sent': result if result in (None, 'sent') else 'uncertain', 'at': known.get('at'), 'text': known.get('text') or next(
        (e['text'] for e in entries_of(send_entries()[0], a.token) if e.get('text')), None), 'conversationUrn': known.get('conversation')}, ensure_ascii=False))


def cmd_send_people(a):
    # JSON: who each logged send went to, by send id, for Delete permanently to pick the ones to forget
    try:
        SENDS_LOG.read_bytes()
    except FileNotFoundError:
        pass  # nothing sent yet
    except OSError as error:  # a log it can't read is never "nothing to forget"
        raise Fail('could not read the send log: ' + type(error).__name__)
    sends = {}
    for e in send_entries()[0]:
        if 'token' not in e:
            continue
        to, s = e.get('to') if isinstance(e.get('to'), dict) else {}, sends.setdefault(e['token'], {'names': set(), 'conversations': set(), 'slugs': set()})
        s['names'] |= {n.strip() for n in str(to.get('name') or '').split(',') if n.strip()}
        s['conversations'] |= {str(c) for c in (to.get('conversationUrn'), e.get('conversation')) if c}
        s['slugs'] |= {str(to['slug']).casefold()} if to.get('slug') else set()
    print(json.dumps({'sends': [{'token': t, **{k: sorted(v) for k, v in s.items()}} for t, s in sends.items()]}, ensure_ascii=False))


def cmd_forget_sends(a):
    # Delete permanently: the entries of these send ids (stdin: {"tokens": [...]}) keep only when, the outcome and
    # the salted id, so a send id already used is still never sent again; who it went to and the text go.
    try:
        given = json.loads(sys.stdin.read() or '{}')
    except ValueError:
        given = None
    if not isinstance(given, dict) or not isinstance(given.get('tokens'), list) or not all(isinstance(t, str) and t for t in given['tokens']):
        raise Fail('give {"tokens": [send ids]} on stdin')
    tokens = set(given['tokens'])
    SENDS_LOG.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with (SENDS_LOG.parent / 'send.lock').open('a') as lock:
        portable.lock(lock)
        try:
            lines = [line for line in SENDS_LOG.read_text().split('\n') if line.strip()]  # only newlines, as send_entries
        except FileNotFoundError:
            lines = []
        out, n = [], 0
        for line in lines:
            try:
                e = json.loads(line)
            except ValueError:
                e = None
            if isinstance(e, dict) and e.get('token') in tokens:
                e, n = {k: v for k, v in {'at': e.get('at'), 'token_sha': token_hash(e['token']), 'kind': e.get('kind'),
                                           'result': e.get('result'), 'forgotten': True}.items() if v is not None}, n + 1
                line = json.dumps(e)
            out.append(line)
        if n:
            temp = SENDS_LOG.with_name(SENDS_LOG.name + '.forget')
            fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, 'w') as f:
                f.write(''.join(line + '\n' for line in out))
                f.flush()
                os.fsync(f.fileno())
            os.replace(temp, SENDS_LOG)
    print(json.dumps({'forgotten': n}))


def cmd_send(a):
    return write_locked(a, send_locked)


def write_locked(a, fn):
    # Serialize intent admission and the one write. Two invocations using the
    # same token cannot both pass the log check before either records intent.
    if not a.yes: return fn(a)
    SENDS_LOG.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    with (SENDS_LOG.parent/'send.lock').open('a') as lock:
        portable.lock(lock)
        return fn(a)


def dry_run():
    """LINKEDIN_INBOX_DRY_RUN=1: --yes resolves the recipient and logs what it would write, and writes nothing."""
    return os.environ.get('LINKEDIN_INBOX_DRY_RUN') == '1'


def cmd_reply(a):
    """An exact dashboard reply. Persist intent before evaluating the single check-and-send call."""
    text = sys.stdin.read(8001).strip()
    if not a.yes or not text or len(text)>8000 or '\x00' in text or not re.fullmatch(
            r'urn:li:msg_conversation:\(urn:li:fsd_profile:[\w-]+,[\w=+/-]+\)', a.conversation):
        raise Fail('an approved reply needs an exact conversation and text up to 8000 characters')
    timings = {}
    try:
        start = time.monotonic()
        SENDS_LOG.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        with (SENDS_LOG.parent / 'send.lock').open('a') as lock:
            try:
                portable.lock(lock, blocking=False)
            except BlockingIOError:
                raise Busy('the LinkedIn send log is busy') from None
            timings['write_lock_ms'] = ms(start)
            if prev := prior_send(a.token, getattr(a, 'again', False)):
                out = ({'sent': 'sent', 'messageUrn': prev.get('message')} if prev['result']=='sent' else {'sent': 'uncertain'})
            elif dry_run():
                out = {'sent': 'dry-run'}
            else:
                out = reply_locked(a.token, a.conversation, text, timings)
    except Busy:
        print(json.dumps({'sent': 'busy', 'timings': timings}))
        return
    print(json.dumps({**out, 'timings': timings}))


def reply_locked(token, conversation, text, timings):
    target = {'conversationUrn': conversation}
    # Errors in lease or opening the tab occur before any intent. Once in the tab, any lost response is uncertain.
    admitted = False
    try:
        with reply_tab(timings) as (label, cdp):
            start = time.monotonic()
            log_send({'token': token, 'result': 'intent', 'to': target, 'text': text})
            admitted = True
            timings['intent_ms'] = ms(start)
            start = time.monotonic()
            params = {'conversation': conversation, 'text': text, 'token': token, 'reply': True, 'send': True}
            try:
                js = SEND_JS.replace('__PARAMS__', json.dumps(params))
                out = with_cookie(label, lambda: evaluate(label, js, 18000, cdp=cdp), cdp=cdp)
            except browser_cdp.TargetCrashed:
                retire_reply_tab(label, cdp)
                raise  # the next approval gets a new tab; this write may have landed
            finally:
                timings['evaluate_ms'] = ms(start)
            timings.update(out.get('timings', {}))
            if code := out.get('error'):
                log_send({'token': token, 'result': 'reply-not-written', 'to': target})
                if code == 'wrong-page':
                    remember_tab(label, False, reply_ledger())
                elif code in ('signed-out', 'security-check', 'browser'):
                    retire_reply_tab(label, cdp)
                return {'sent': 'not-sent', 'code': code}
            start = time.monotonic()
            log_send({'token': token, 'result': out.get('sent') or 'uncertain', 'to': target,
                      'status': out.get('status'), 'message': out.get('messageUrn'), 'conversation': conversation})
            timings['receipt_ms'] = ms(start)
            if out.get('status') == 401:
                retire_reply_tab(label, cdp)
            return {k: out[k] for k in ('sent', 'status', 'messageUrn') if k in out}
    except Busy:
        raise
    except Exception:
        return {'sent': 'uncertain'} if admitted else {'sent': 'not-sent', 'code': 'browser'}


MESSAGE_URN = r'urn:li:msg_message:\(urn:li:fsd_profile:[\w-]+,[\w=+/-]+\)'
CONVERSATION_URN = r'urn:li:msg_conversation:\(urn:li:fsd_profile:[\w-]+,[\w=+/-]+\)'


def cmd_react(a):
    """The owner's dashboard reaction on one message: the same send log, lock, tab and checks as an approved reply.
    The caller checks the Machine's linkedin_reactions setting. Never retried by itself."""
    if (not a.yes or not re.fullmatch(CONVERSATION_URN, a.conversation) or not re.fullmatch(MESSAGE_URN, a.message)
            or a.message.split(',')[0].removeprefix('urn:li:msg_message:') != a.conversation.split(',')[0].removeprefix('urn:li:msg_conversation:')
            or not a.emoji or len(a.emoji) > 32 or not a.token):
        raise Fail('a reaction needs an exact conversation, a message in it, one emoji and a send id')
    target = {'conversationUrn': a.conversation, 'message': a.message}
    entry = {'token': a.token, 'kind': 'reaction', 'to': target, 'emoji': a.emoji, 'remove': a.remove}
    try:
        SENDS_LOG.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        with (SENDS_LOG.parent / 'send.lock').open('a') as lock:
            try:
                portable.lock(lock, blocking=False)
            except BlockingIOError:
                raise Busy('the LinkedIn send log is busy') from None
            if prev := prior_send(a.token):
                out = {'sent': 'sent' if prev['result'] == 'sent' else 'uncertain'}
            elif dry_run():
                log_send({**entry, 'result': 'dry-run'})
                out = {'sent': 'dry-run'}
            else:
                out = react_locked(a, entry)
    except Busy:
        out = {'sent': 'busy'}
    print(json.dumps(out))


def react_locked(a, entry):
    admitted = False
    try:
        with reply_tab({}) as (label, cdp):
            log_send({**entry, 'result': 'intent'})
            admitted = True
            params = {'conversation': a.conversation, 'message': a.message, 'emoji': a.emoji, 'remove': a.remove}
            js = REACT_JS.replace('__PARAMS__', json.dumps(params))
            out = with_cookie(label, lambda: evaluate(label, js, 18000, cdp=cdp), cdp=cdp)
            if code := out.get('error'):
                log_send({**entry, 'result': 'reply-not-written'})
                if code == 'wrong-page':
                    remember_tab(label, False, reply_ledger())
                elif code in ('signed-out', 'security-check', 'browser'):
                    retire_reply_tab(label, cdp)
                return {'sent': 'not-sent', 'code': code}
            log_send({**entry, 'result': out.get('sent') or 'uncertain', 'status': out.get('status')})
            return {k: out[k] for k in ('sent', 'status') if k in out}
    except Busy:
        raise
    except Exception:
        return {'sent': 'uncertain'} if admitted else {'sent': 'not-sent', 'code': 'browser'}


def retire_reply_tab(label, cdp):
    ledger = reply_ledger()
    remember_tab(label, False, ledger)  # invalidate even if the browser cannot close the tab
    close_tab(label, ledger, cdp=cdp)


def send_locked(a):
    text = (a.text or '').strip()
    if not text:
        raise Fail('--text is empty')
    if len(text) > 8000:
        raise Fail('--text is longer than LinkedIn allows')
    token = a.token or str(uuid.uuid4())
    if a.yes:
        prev = prior_send(token, getattr(a, 'again', False))
        if prev:
            raise Fail('this send (token ' + token + ') was already attempted at ' + prev['at'] + ' with result "'
                       + prev['result'] + '"; not sending again')
    params = {'which': a.to or '', 'profile': a.profile or '', 'conversation': a.conversation or '', 'text': text, 'token': token,
              'send': False, 'ids': load_ids()}

    def go(label):
        res = evaluate_when_ready(label, SEND_JS.replace('__PARAMS__', json.dumps(params)))
        if not a.yes or res.get('error'):
            return res
        if dry_run():
            log_send({'token': token, 'result': 'dry-run', 'to': res['preview'], 'text': text})
            return {'sent': 'dry-run', 'target': res['preview']}
        # Same tab, second call: preview resolved fine, now write once with the logged intent.
        log_send({'token': token, 'result': 'intent', 'to': res['preview'], 'text': text})
        try:
            out = evaluate(label, SEND_JS.replace('__PARAMS__', json.dumps({**params, 'send': True})), write=True)
        except Exception as e:
            out = {'sent': 'uncertain', 'detail': str(e)[:200]}
        log_send({'token': token, 'result': out.get('sent') or out.get('error') or 'uncertain',
                  'to': out.get('target') or res['preview'], 'status': out.get('status'),
                  'message': out.get('messageUrn'), 'conversation': out.get('conversationUrn'),
                  'detail': out.get('detail')})
        return out

    res = with_tab(NEUTRAL_URL, go)
    err = res.get('error') if 'sent' not in res else None  # after the write: what is known of it, printed below
    if err == 'signed-out':
        raise Fail('LinkedIn is signed out in the OpenClaw browser; sign in there once and retry')
    if err == 'security-check':
        raise Fail('LinkedIn asked for a security check; finish it in the OpenClaw browser')
    if err == 'no-match':
        raise Fail('no recipient matches; use a number or name from `linkedin-inbox list`, or --profile SLUG')
    if err == 'ambiguous':
        raise Fail('several conversations match: ' + '; '.join(res.get('options', [])[:8]))
    if err:
        raise Fail('LinkedIn lookup failed: ' + str(res.get('detail') or err), err, res.get('status'))
    if a.json:
        print(json.dumps({'token': token, **res}, ensure_ascii=False, indent=1))
        if res.get('sent') not in (None, 'sent', 'dry-run'):
            sys.exit(4)
    elif 'preview' in res:
        t = res['preview']
        print('Would send to ' + t['name'] + (' · ' + t['headline'] if t.get('headline') else '') + ':')
        print(text)
        print('(preview only; add --yes to send)')
    elif res.get('sent') in ('sent', 'dry-run'):
        print(('Sent to ' if res['sent'] == 'sent' else 'Dry run, nothing sent to ') + res['target']['name'] + '.')
    elif res.get('sent') == 'failed':
        raise Fail('LinkedIn refused the message (HTTP ' + str(res.get('status')) + '); nothing was sent')
    else:
        raise Fail('unclear whether the message was sent; check the conversation before retrying (token ' + token + ')')


def cmd_sync(a):
    state=json.loads(a.state or '{}')
    res = run('sync', since=a.since, state=state, side=SIDE_CATEGORIES)
    print(json.dumps(res, ensure_ascii=False))


def cmd_history(a):
    res = run('history', since=a.since, until=a.until, count=max(1, min(a.count, 20)), state=json.loads(a.state or '{}'))
    print(json.dumps(res, ensure_ascii=False))


def cmd_connections(a):
    res = run('connections', start=max(0, a.start), count=max(1, min(a.count, 40)), decoration=CONNECTIONS_DECORATION)
    print(json.dumps(res, ensure_ascii=False))


def cmd_catch_up(a):
    js = CATCH_UP_JS.replace('__PARAMS__', json.dumps({'kind': a.kind, 'path': CATCH_UP[a.kind]}))
    print(json.dumps(checked(with_tab(NEUTRAL_URL, lambda label: evaluate_when_ready(label, js))), ensure_ascii=False))


def cmd_verify(a):
    # Was an earlier send (by token) delivered? The send log first, then the conversation itself.
    entries, damaged=send_entries()
    mine = entries_of(entries, a.token)
    done = next((e for e in reversed(mine) if e.get('result') == 'sent'), None)
    if done:
        print(json.dumps({'found': True, 'message': done.get('message'), 'via': 'log'}))
        return
    intent = next((e for e in reversed(mine) if e.get('result') == 'intent'), None)  # the last try's
    if not intent:
        print(json.dumps({'found': False, 'attempted': None, 'history_damaged': damaged}))
        return
    conv = next((e.get('conversation') for e in reversed(mine) if e.get('conversation')), None) \
        or (intent.get('to') or {}).get('conversationUrn')
    if not conv:
        print(json.dumps({'found': False, 'attempted': True, 'checkable': False}))
        return
    # Text/time alone cannot prove a send: an older identical message may exist.
    # If the provider omits originToken, the outcome stays unknown, never resend.
    res = run('verify', which=conv, token=a.token, text=intent.get('text', ''))
    found = res.get('found') or []
    print(json.dumps({'found': len(found) == 1, 'message': found[0] if len(found) == 1 else None,
                      'attempted': True, 'matches': len(found)}))


def cmd_invite(a):
    return write_locked(a, invite_locked)


def invite_locked(a):
    note = ' '.join((a.note or '').split())
    if len(note) > NOTE_MAX:
        raise Fail('--note is longer than LinkedIn allows (' + str(NOTE_MAX) + ' characters)')
    token = a.token or str(uuid.uuid4())
    if a.yes:
        prev = prior_send(token)
        if prev:
            raise Fail('this invite (token ' + token + ') was already attempted at ' + prev['at'] + ' with result "'
                       + prev['result'] + '"; not sending again')
    params = {'profile': a.profile.strip(), 'note': note, 'send': False, 'url': INVITE_URL}

    def go(label):
        res = evaluate_when_ready(label, INVITE_JS.replace('__PARAMS__', json.dumps(params)))
        if not a.yes or res.get('error'):
            return res
        if dry_run():
            log_send({'token': token, 'kind': 'invite', 'result': 'dry-run', 'to': res['preview'], 'text': note})
            return {'sent': 'dry-run', 'target': res['preview']}
        log_send({'token': token, 'kind': 'invite', 'result': 'intent', 'to': res['preview'], 'text': note})
        try:
            out = evaluate(label, INVITE_JS.replace('__PARAMS__', json.dumps({**params, 'send': True})), write=True)
        except Exception as e:
            out = {'sent': 'uncertain', 'detail': str(e)[:200]}
        log_send({'token': token, 'kind': 'invite', 'result': out.get('sent') or out.get('error') or 'uncertain',
                  'reason': out.get('reason') or out.get('error'), 'to': out.get('target') or res['preview'],
                  'status': out.get('status'), 'invitation': out.get('invitation'), 'detail': out.get('detail')})
        return out

    res = with_tab(NEUTRAL_URL, go)
    err = res.get('error') if 'sent' not in res else None
    if err == 'signed-out':
        raise Fail('LinkedIn is signed out in the OpenClaw browser; sign in there once and retry')
    if err == 'security-check':
        raise Fail('LinkedIn asked for a security check; finish it in the OpenClaw browser')
    if err == 'no-match':
        raise Fail('no LinkedIn profile matches "' + params['profile'] + '"')
    if err:
        raise Fail('LinkedIn lookup failed: ' + str(res.get('detail') or err), err, res.get('status'))
    if a.json:
        print(json.dumps({'token': token, **res}, ensure_ascii=False, indent=1))
        if res.get('sent') not in (None, 'sent', 'dry-run', 'skipped'):
            sys.exit(4)
        return
    t = res.get('preview') or res.get('target') or {}
    who = t.get('name') or params['profile']
    if 'preview' in res:
        print('Would invite ' + who + (' · ' + t['headline'] if t.get('headline') else '')
              + (' (' + t['relationship'] + ' already)' if t.get('relationship') else '') + (':\n' + note if note else ''))
        print('(preview only; add --yes to send)')
    elif res['sent'] in ('sent', 'dry-run', 'skipped'):
        print({'sent': 'Invited ', 'dry-run': 'Dry run, nothing sent to ', 'skipped': 'Not needed (' + str(res.get('reason')) + '): '}[res['sent']] + who + '.')
    elif res['sent'] == 'failed':
        raise Fail('LinkedIn refused the invite (HTTP ' + str(res.get('status')) + (', ' + res['error'] if res.get('error') else '') + '); nothing was sent')
    else:
        raise Fail('unclear whether the invite was sent; never retry it blindly (token ' + token + ')')


CONNECTED_PAGES = 5  # of 40 connections, at most, for one look at who accepted


def connected(slugs, since=None):
    """Which of these profiles are connected, from the newest page of My Network > Connections (the page `connections`
    reads): one read for every pending invite at once. A slug or the member an invite recorded for it may match.
    since: when they were last looked for (ms); more pages while there are newer connections than that."""
    members = {}
    for e in send_entries()[0]:
        to = e.get('to') or {}
        if e.get('kind') == 'invite' and to.get('slug') and to.get('member'):
            members[to['slug'].lower()] = str(to['member']).replace('urn:li:fsd_profile:', '')
    out = {slug: {'connected': False} for slug in slugs}
    for n in range(CONNECTED_PAGES):
        got = run('connections', start=n * 40, count=40, decoration=CONNECTIONS_DECORATION)
        page = got['connections']
        for slug in slugs:
            hit = next((c for c in page if c.get('slug', '').lower() == slug.lower() or c.get('member') == slug
                        or members.get(slug.lower()) and c.get('member') == members[slug.lower()]), None)
            if hit:
                out[slug] = {'connected': True, 'connected_at': hit.get('connected_at')}
        oldest = page[-1].get('connected_at') if page else None
        if not since or not got.get('more') or not oldest or oldest < since or all(o['connected'] for o in out.values()):
            break
    return out


def cmd_relationship(a):
    print(json.dumps(connected([s.strip() for s in a.profile], a.since), ensure_ascii=False))


def cmd_verify_invite(a):
    # Did an earlier invite (by token) go out? The log first; for an unclear one, whether they are connected now.
    entries, damaged = send_entries()
    mine = entries_of(entries, a.token)
    done = next((e for e in reversed(mine) if e.get('result') in ('sent', 'skipped')), None)
    if done:
        print(json.dumps({'found': True, 'result': done['result'], 'reason': done.get('reason'), 'via': 'log'}))
        return
    intent = next((e for e in mine if e.get('result') == 'intent'), None)
    if not intent:
        print(json.dumps({'found': False, 'attempted': None, 'history_damaged': damaged}))
        return
    slug = (intent.get('to') or {}).get('slug')
    if slug and connected([slug])[slug]['connected']:
        print(json.dumps({'found': True, 'result': 'connected', 'via': 'connections'}))
        return
    # A pending invite can't be told apart from one that never went: unknown, never sent again.
    print(json.dumps({'found': False, 'attempted': True, 'checkable': False}))


def cmd_discover(a):
    print('Opening LinkedIn messaging once to read its current query ids '
          '(this opens your latest conversation, which LinkedIn marks as read).', file=sys.stderr)

    def grab(label):
        for _ in range(30):
            time.sleep(1)
            ids = evaluate(label, DISCOVER_JS, 10000)
            if ids.get('conversations') and ids.get('messages'):
                return ids
        return ids

    ids = with_tab('https://www.linkedin.com/messaging/', grab)
    if not ids.get('conversations'):
        raise Fail('could not find the messaging query ids; is LinkedIn signed in in the OpenClaw browser?')
    IDS_FILE.parent.mkdir(parents=True, exist_ok=True)
    IDS_FILE.write_text(json.dumps({**load_ids(), **ids}, indent=1) + '\n')
    print('Saved: ' + ', '.join(f'{k}={v}' for k, v in ids.items()))


def main():
    ap = argparse.ArgumentParser(prog='linkedin-inbox', description='LinkedIn messages via the OpenClaw browser.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('list', help='recent conversations (newest first)')
    p.add_argument('--unread', action='store_true', help='only unread conversations')
    p.add_argument('--limit', type=int, default=20)
    p.add_argument('--json', action='store_true')
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser('show', help='messages in one conversation')
    p.add_argument('which', help='number from `list`, or part of the person\'s name')
    p.add_argument('--limit', type=int, default=20, help='last N messages')
    p.add_argument('--json', action='store_true')
    p.set_defaults(fn=cmd_show)
    p = sub.add_parser('send', help='send a message (preview unless --yes)')
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--to', help='number or name from `list` (existing conversation)')
    g.add_argument('--conversation', help='exact conversation URN (as given by `sync`)')
    g.add_argument('--profile', help='LinkedIn profile slug, e.g. ada-lovelace from /in/ada-lovelace/')
    p.add_argument('--text', required=True)
    p.add_argument('--send-id', '--token', dest='token', help='idempotency key; an id already used is never sent again')
    p.add_argument('--yes', action='store_true', help='really send (only after explicit approval)')
    p.add_argument('--again', action='store_true', help='with a used --send-id: the owner sends an unclear one once more')
    p.add_argument('--json', action='store_true')
    p.set_defaults(fn=cmd_send)
    p = sub.add_parser('reply', help='send an approved reply in an exact conversation (text on stdin)')
    p.add_argument('--conversation', required=True)
    p.add_argument('--send-id', dest='token', required=True)
    p.add_argument('--again', action='store_true', help='with a used --send-id: the owner sends an unclear one once more')
    p.add_argument('--yes', action='store_true')
    p.set_defaults(fn=cmd_reply)
    p = sub.add_parser('react', help='JSON: add (or with --remove take back) your reaction on one message')
    p.add_argument('--conversation', required=True)
    p.add_argument('--message', required=True)
    p.add_argument('--emoji', required=True)
    p.add_argument('--remove', action='store_true')
    p.add_argument('--send-id', dest='token', required=True)
    p.add_argument('--yes', action='store_true')
    p.set_defaults(fn=cmd_react)
    p = sub.add_parser('sync', help='JSON: messages newer than --since (ms) in recently active conversations')
    p.add_argument('--since', type=int, required=True)
    p.add_argument('--state', help='committed page cursors from the assistant database')
    p.set_defaults(fn=cmd_sync)
    p = sub.add_parser('history', help='JSON: one small page of older messages, from --since to --until (ms)')
    p.add_argument('--since', type=int, required=True)
    p.add_argument('--until', type=int, required=True)
    p.add_argument('--count', type=int, default=10)
    p.add_argument('--state', help='the cursors the last step returned')
    p.set_defaults(fn=cmd_history)
    p = sub.add_parser('connections', help='JSON: one page of your connections (name, headline, profile link), newest first')
    p.add_argument('--start', type=int, default=0)
    p.add_argument('--count', type=int, default=40)
    p.set_defaults(fn=cmd_connections)
    p = sub.add_parser('catch-up', help='JSON: who changed jobs or has a birthday, on My Network > Catch up')
    p.add_argument('--kind', choices=sorted(CATCH_UP), required=True)
    p.set_defaults(fn=cmd_catch_up)
    p = sub.add_parser('verify', help='JSON: did the send with this token land?')
    p.add_argument('--send-id', '--token', dest='token', required=True)
    p.set_defaults(fn=cmd_verify)
    p = sub.add_parser('invite', help='send a connection request (preview unless --yes)')
    p.add_argument('--profile', required=True, help='LinkedIn profile slug, e.g. ada-lovelace from /in/ada-lovelace/')
    p.add_argument('--note', help='the note with the request (at most %d characters)' % NOTE_MAX)
    p.add_argument('--send-id', '--token', dest='token', help='idempotency key; an id already used is never sent again')
    p.add_argument('--yes', action='store_true', help='really send (only after explicit approval)')
    p.add_argument('--json', action='store_true')
    p.set_defaults(fn=cmd_invite)
    p = sub.add_parser('relationship', help='JSON: which of these profiles are connected (newest connections)')
    p.add_argument('--profile', required=True, action='append', help='profile slug; repeat for several')
    p.add_argument('--since', type=int, help='when they were last looked for (ms): connections back to then, not only the newest page')
    p.set_defaults(fn=cmd_relationship)
    p = sub.add_parser('verify-invite', help='JSON: did the invite with this token go out?')
    p.add_argument('--send-id', '--token', dest='token', required=True)
    p.set_defaults(fn=cmd_verify_invite)
    p = sub.add_parser('receipt', help='JSON: what the send log knows of this send id (no browser)')
    p.add_argument('--send-id', '--token', dest='token', required=True)
    p.set_defaults(fn=cmd_receipt)
    p = sub.add_parser('discover', help='refresh LinkedIn query ids after LinkedIn changes them')
    p.set_defaults(fn=cmd_discover)
    p = sub.add_parser('send-people', help='JSON: who each logged send went to, by send id (no texts)')
    p.set_defaults(fn=cmd_send_people)
    p = sub.add_parser('forget-sends', help='Delete permanently: keep only when, outcome and a salted id of these sends (stdin JSON)')
    p.set_defaults(fn=cmd_forget_sends)
    a = ap.parse_args()
    try:
        a.fn(a)
    except Fail as e:
        print('linkedin-inbox: ' + str(e), file=sys.stderr)
        print(failed_line(e), file=sys.stderr)
        sys.exit(2)
    except subprocess.TimeoutExpired as e:
        print('linkedin-inbox: the browser did not answer in time; try again', file=sys.stderr)
        print(failed_line(e), file=sys.stderr)
        sys.exit(2)
    except Exception as e:  # its traceback and exit code 1 stay as they were: a send counts that as unclear
        traceback.print_exc()
        print(failed_line(e), file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
