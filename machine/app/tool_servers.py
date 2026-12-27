"""Which of the owner's tool servers (mcp.servers in OpenClaw's config) a to-do's run starts without.

OpenClaw connects to every configured tool server before a run's first word, and waits for the slowest: one that doesn't
answer costs its whole timeout, in every run, also in runs that never use it. So a run leaves out a server no to-do's run
used in the last USED_DAYS, unless the to-do, the owner's own words on it or a skill that fits it names the server or its service. It is the
session's own switch in OpenClaw (sessions.patch toolOverrides, sent by helpers/preparation-run.mjs): the config is only
read here, and scheduled jobs and the owner's own chats keep every server.

Kept whenever it isn't sure: too little history to go by, a server that is new here, a confirmed step (its instructions
may need any), a server The Machine set up itself. Only names under mcp.servers are ever switched: OpenClaw's plugins,
The Machine's bridge among them, aren't tool servers. A run that needs one left out says so (preparation_blocked with
tool_server) and carries on by itself in the same session with it on; that to-do then keeps it.

What was used, and what a session runs without: machine/store/tool_server_use.py."""
import datetime as dt
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from machine.people import follow_ups
from machine.knowledge import gbrain
from machine.sending import github_route
from machine import kept_answer, openclaw_off, own_address
from machine.app import start_message
from machine.config import LOG
from machine.credentials import openclaw_side
from machine.owner_error import OwnerError
from machine.sources import live_lookup
from machine.store import tool_server_use
from timeutil import now

CONFIG = 'leave_out_tool_servers'
USED_DAYS = 30
MIN_RUNS = 20    # runs with calls on record in those days before "never used" says anything
MOST = 50        # servers switched per session, and names told
OWN = {gbrain.SERVER}  # set up by The Machine itself
# Words of a server's name or address that don't say which service it is
GENERIC = {'mcp', 'server', 'servers', 'remote', 'local', 'api', 'app', 'www', 'http', 'https', 'sse', 'stdio', 'tool', 'tools', 'extra', 'main',
           'default', 'gateway', 'prod', 'production', 'staging', 'the', 'com', 'net', 'org', 'dev', 'npx', 'uvx', 'node', 'bun',
           'python', 'python3', 'docker', 'run', 'bash', 'latest', 'localhost', 'json', 'index', 'dist', 'bin'}
KEPT = (600, 24 * 3600)  # seconds what was used is kept: fresh, and still good while it is read again beside a start
CONTINUED = 'tool-server:'  # a run carried on with a server switched back on: its decision id, then the ended run's job id


def configured(config):
    """{name: its settings} of the tool servers that are on in OpenClaw's config; {} when it can't be read."""
    try:
        servers = json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))['mcp']['servers']
        return {str(n): s for n, s in servers.items() if isinstance(s, dict) and s.get('enabled', True) is not False}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {}


def words(name, server):
    """What names this server or its service in a text: the words of its name, its address's host and path, and its
    command. Never its query, headers or environment, which hold keys."""
    parts = [name]
    try:
        url = urlsplit(str(server.get('url') or ''))
        host = url.hostname or ''
        parts += [host.rpartition('.')[0] or host, url.path]  # its ending (.ai, .com) names no service
    except ValueError:
        pass
    args = server.get('args')
    for part in (server.get('command'), *(args if isinstance(args, list) else ())):
        if isinstance(part, str) and not part.startswith('-') and '=' not in part:
            parts.append(part if part.startswith('@') else part.rstrip('/').rsplit('/', 1)[-1])
    found = {w for p in parts for w in re.findall(r'[^\W_]+', p.lower()) if len(w) > 2 and not w.isdigit()} - GENERIC
    return found or {name.lower()}


def named(text, name, server):
    return any(re.search(r'(?<![^\W_])' + re.escape(w) + r'(?![^\W_])', text) for w in {name.lower(), *words(name, server)})


def note(names, suggestion_id, job_id):
    listed = ', '.join(' '.join(n.split())[:60] for n in names)
    return ('\n\nTool servers not connected in this run, because no to-do used them lately: ' + listed + '. Only when this task truly '
            f'needs one: assistant_signals preparation_blocked args suggestion_id={suggestion_id}, job_id={job_id}, tool_server=<its name>, '
            'reason=<what you need it for>, then end your turn. This to-do carries on by itself in this session with it connected. '
            'Never ask the owner to connect it, and never say you have no access to that service.')


class ToolServersApp:
    ACTIONS = {}

    def ai_openclaw(self):
        """With an OpenClaw of the owner's on this computer, this Machine's addresses for it: `local`, for a dashboard opened on this computer,
        and `own`, the dashboard's, for one opened elsewhere ('' without). Else None: then OpenClaw takes the address other AIs do."""
        if self.config.get('manage_url'):
            return None
        settings = Path.home() / '.openclaw/openclaw.json' if openclaw_off.never(self.config) else openclaw_side.settings_file(self.config)
        if not settings.is_file():
            return None
        own = self.ai_issuer()
        return {'local': own_address.local(self.config), 'own': own + '/mcp' if own.startswith('https://') else ''}

    def servers_left_out(self, job, request, start):
        """The servers this run starts without. Switches a session that ran without some back, too: request
        ['servers_off'] is the whole list, [] to put every one back, and absent when there is nothing to change."""
        servers, session, off = configured(self.config), request['session_job_id'], []
        # The Machine itself is never in a run of ours, and it isn't told. An OpenClaw that can't leave it out doesn't get the run
        us = [n for n, s in {**own_address.from_plugins(openclaw_side.state_dir(self.config)), **servers}.items() if own_address.ours(self.config, s, n)]
        servers = {n: s for n, s in servers.items() if not live_lookup.needless(self.config, s, n)}
        if servers:
            with self.store.connect() as db:
                known = tool_server_use.first_seen(db, servers)  # a short write of its own: what follows only reads
            with self.store.connect() as db:
                off = self._servers_unused(db, job, start, servers, known)
        with self.store.connect() as db:
            before = tool_server_use.ever_off(db, session)
            if off or before:
                tool_server_use.set_off(db, session, off)
        if us or off or before:
            request['servers_off'] = [*us, *off][:MOST]
        if us:
            request['servers_never'] = us[:MOST]
        if off:
            LOG.info('tool servers left out job=%s count=%s of=%s', job['job_id'], len(off), len(servers))
            start.add('tool_servers', note(off, job['suggestion_id'], job['job_id']), start_message.HOW_TO_READ)

    def _servers_unused(self, db, job, start, servers, known):
        if self.config.get(CONFIG, True) is False or job.get('finish'):
            return []
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=USED_DAYS)).isoformat()
        maybe = self.servers_maybe(servers, known, since)
        if not maybe:
            return []
        calling, runs, first = self.servers_used(maybe, since)
        if runs < MIN_RUNS or not first or first > since:
            return []
        maybe = [n for n in maybe if n not in calling | tool_server_use.asked_back(db, job['suggestion_id'], since)]
        if not maybe:
            return []
        text = self._servers_text(db, job, start)
        ways = github_route.access(self.config, told=True)
        github = ways['mcp'] if github_route.way(ways) == 'mcp' else None  # the run is told to write to GitHub through it
        return [n for n in maybe if n != github and not named(text, n, servers[n])][:MOST]

    def servers_used(self, names, since):
        """tool_server_use.used, kept: it reads the names of a month's calls, seconds on a Machine that works a lot. What
        a to-do asked back since is read each time (asked_back), so an older answer costs no run a server it had."""
        def read():
            with self.store.connect() as db:
                return tool_server_use.used(db, names, since)
        kept = self.__dict__.setdefault('_servers_kept', kept_answer.Kept('tool servers used', *KEPT))
        return kept.get(tuple(names), read)

    def servers_ready(self):
        """What was used, read before a press (prep_context.make_ready)."""
        if self.config.get(CONFIG, True) is False or not (servers := configured(self.config)):
            return
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=USED_DAYS)).isoformat()
        with self.store.connect() as db:
            known = tool_server_use.first_seen(db, servers)
        if maybe := self.servers_maybe(servers, known, since):
            self.servers_used(maybe, since)

    @staticmethod
    def servers_maybe(servers, known, since):
        return [n for n in servers if n and n not in OWN and known[n] <= since]

    def _servers_text(self, db, job, start):
        """What may name a server: the to-do as saved, the owner's own words on it, and the skills that fit it. Not who
        they are (USER.md, facts, rules, projects, accounts), nor the messages it came from: a company's name stands in
        all of those, and says nothing about needing its tools. A run that does need one gets it back."""
        sid = job['suggestion_id']
        texts = [str(v) for v in tuple(db.execute('SELECT title,body,done_when FROM suggestions WHERE id=?', (sid,)).fetchone() or ()) if v]
        texts += [str(r[0]) for r in db.execute("SELECT feedback FROM decisions WHERE suggestion_id=? AND coalesce(feedback,'')!=''", (sid,))]
        texts += [str(v) for v in (job.get('next_step'), job.get('redo'), job.get('redo_fix'), job.get('ai_answer'), job.get('scheduled_check')) if v]
        texts += [text.split(follow_ups.OTHER_SKILLS)[0] for name, text, *_ in start.blocks if name == 'skills']  # not the index of every other one
        fitting, _ = self.prep_skills(sid, (getattr(start, 'parts', None) or {}).get('rules') or '') or ((), ())
        texts += [f"{k.get('name') or ''} {k.get('body') or ''}" for k in fitting]
        return '\n'.join(texts).lower()

    def tool_server_back(self, args):
        """A run needs a server it was started without: it is on from its next turn, which starts by itself."""
        name, sid, job_id = args['tool_server'], args['suggestion_id'], args['job_id']
        if any(args.get(k) is not None for k in ('questions', 'connect', 'move_to', 'use_event_ids')):
            raise ValueError('Give tool_server by itself: this is no blocker, the to-do carries on with it connected')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            job = db.execute('SELECT session_job_id FROM preparations WHERE suggestion_id=? AND job_id=?', (sid, job_id)).fetchone()
            if not job:
                raise OwnerError('Preparation canceled or replaced')
            off = tool_server_use.off(db, job['session_job_id'] or job_id)
            if not isinstance(name, str) or name not in off:
                raise ValueError('tool_server: ' + ('one of ' + ', '.join(sorted(off)) if off else 'every tool server is connected in this run already'))
            if not self.store.resume_tool_server(db, sid, job_id, CONTINUED + job_id, name):
                raise OwnerError('Preparation canceled or replaced')
            tool_server_use.ask_back(db, sid, name)
        LOG.info('tool server back on job=%s', job_id)
        return {'status': 'resumed', 'note': 'This to-do carries on by itself in this session with that server connected. Stop here: end your turn now.'}
