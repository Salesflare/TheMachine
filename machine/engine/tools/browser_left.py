"""Tabs a lost run left open. A run that ends closes what it only read in (Browser.over); one that was cut off by a restart of the app
never gets there, and when it goes on, it has a new Browser that doesn't close them either. Once after each start of the app they are
closed here, by what the record already says (Browser.stands, kept with each step): only a tab that run opened itself, that no run of its
to-do worked in or kept, that is still on the page it was left on, and in which nothing is typed or waiting to be signed in to."""
from __future__ import annotations

import datetime as dt
import sqlite3

from machine.browser import stands
from machine.config import LOG
from machine.engine.tools import browser_owner, browser_start
from machine.engine.tools.browser_chrome import Chrome, Trouble

LAYER = 3
DAYS = 7
LOST = '''SELECT r.id,p.session_job_id FROM runtime_runs r JOIN preparation_runs p ON p.job_id=r.id
  WHERE r.kind='preparation' AND r.at>=? AND p.finished_at IS NOT NULL AND (r.resumed=1 OR r.status IS NULL OR r.status='lost')
  AND NOT EXISTS(SELECT 1 FROM preparation_runs x WHERE x.session_job_id=p.session_job_id AND x.finished_at IS NULL)
  AND NOT EXISTS(SELECT 1 FROM preparations q WHERE q.suggestion_id=p.suggestion_id AND q.status IN ('blocked','queued','starting','running'))'''

# Whether a field in this frame holds anything but what the page was sent with. unsent() knows what was typed only while its own script
# listens, and after a restart that is a new one. What the page's own scripts filled in counts too: then the tab stays, which is safe.
FILLED = '''() => {
  const all = root => [...root.querySelectorAll('*')].flatMap(el => el.shadowRoot ? [el, ...all(el.shadowRoot)] : [el]);
  return all(document).some(el => el.isContentEditable && !el.parentElement?.isContentEditable ? el.textContent.trim() :
    el.matches('textarea') ? el.value !== el.defaultValue :
    el.matches('select') ? [...el.options].some(o => o.selected !== o.defaultSelected) && el.selectedIndex > 0 :
    el.matches('input:not([type=hidden],[type=search],[type=submit],[type=button],[type=reset],[type=image])') &&
      (/^(checkbox|radio)$/.test(el.type) ? el.checked !== el.defaultChecked : el.type === 'file' ? el.files.length : el.value !== el.defaultValue)) || document.designMode === 'on';
}'''


def left(db, now):
    """{DevTools target ID: address} of the tabs lost runs had open and only read in."""
    try:
        lost = db.execute(LOST, ((now - dt.timedelta(days=DAYS)).isoformat(),)).fetchall()
    except sqlite3.OperationalError:  # no run of our own engine yet
        return {}
    found = {}
    for job, session in lost:
        steps = {}
        for row in db.execute("""SELECT c.job_id,c.tool,c.result FROM preparation_calls c JOIN preparation_runs p ON p.job_id=c.job_id
                                 WHERE p.session_job_id=? AND c.tool='browser' ORDER BY c.started_at DESC,c.rowid DESC LIMIT 1000""", (session,)):
            if stood := stands(row):
                steps.setdefault(row['job_id'], []).append(stood)
        seen = [s['tab'] for of in steps.values() for s in of if s.get('tab')]
        needed = {t.get('targetId') for t in seen if t.get('worked') or t.get('stays')}
        mine = [s['tab'] for s in steps.get(job, ()) if s.get('tab')]
        for target in steps[job][0]['open'] if job in steps else ():
            page = next((t.get('url') for t in mine if t.get('targetId') == target), None)
            if page and target not in needed:
                found[target] = page
    return found


def close(config, tabs):
    """How many of these were closed. Nothing is started for it, and nothing is done while the owner has control or that can't be told."""
    where = browser_start.place(config)
    if not tabs or not browser_start.answers(where.base) or browser_owner.Owner(config)() is not False:
        return 0
    chrome, closed = Chrome(where.base), 0
    try:
        for open_now in chrome.targets():
            target = open_now['targetId']
            if tabs.get(target) != str(open_now.get('url') or '')[:1000]:  # not theirs, or somebody went on in it
                continue
            try:
                tab = chrome.attach(target)
                if chrome.unsent(tab)['left'] or any(chrome.run(tab, *frame, FILLED, timeout=3) for frame in chrome.frames(tab)):
                    chrome.let_go(tab)
                else:
                    chrome.shut(tab)
                    closed += 1
            except (Trouble, KeyError, TypeError):  # a page that can't tell stays
                continue
    finally:
        chrome.close()
    return closed


def tidy(app, now):
    """Once per start of the app, on a thread of its own."""
    try:
        with app.store.connect() as db:
            tabs = left(db, now)
        if tabs and (closed := close(app.config, tabs)):
            LOG.info('browser tabs of lost runs closed count=%s', closed)
    except (Trouble, OSError, RuntimeError, sqlite3.Error, browser_start.Unsure, browser_start.browser_cdp.CdpError) as error:
        LOG.warning('browser tabs of lost runs left error=%s', type(error).__name__)
