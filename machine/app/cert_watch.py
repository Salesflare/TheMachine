"""A certificate for this Machine's address for AIs that this Machine did not ask for: the owner is told.

Every certificate browsers trust is in the public certificate logs. Whoever took over the DNS of themachine.computer
could get one for <name>.mcp.themachine.computer and pose as it (docs/ai-connections.md, "A passkey"); that shows there.
Once a day a self-hosted Machine asks Cert Spotter, which reads those logs, for the certificates of its own address,
and compares their public keys with the ones it asked for itself (ai_reach.asked_for). A wildcard over the address
counts too. Ones from before it started noting its own are left alone: an older version's, or another computer's.

This tells, it does not prevent, and it can be a day or more late. The address's name is all that is sent, and that is
public in the logs already. An answer that doesn't come is asked again later, and says nothing to the owner."""
import datetime as dt
import json
import random
import urllib.parse
import urllib.request

from machine.ai import reach as ai_reach
import i18n
import timeutil
from machine.app import passkey_notice
from machine.config import LOG
from machine.faults import loop_failed

LOGS = 'https://api.certspotter.com/v1/issuances'
DAY, AGAIN = 86400, 6 * 3600   # seconds to the next look, and after one that got no answer
FIRST = (600, 3600)            # seconds after a start: not all Machines at once after the nightly update
ANSWER_MAX = 2_000_000
TAG = 'ai-certificate'


def issued(host, timeout=30):
    """The unexpired certificates for this address in the public logs. Raises OSError or ValueError."""
    query = urllib.parse.urlencode({'domain': host, 'match_wildcards': 'true', 'expand': 'dns_names'})
    request = urllib.request.Request(LOGS + '?' + query, headers={'Accept': 'application/json', 'User-Agent': 'TheMachine'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        found = json.loads(response.read(ANSWER_MAX))
    if not isinstance(found, list) or not all(isinstance(c, dict) for c in found):
        raise ValueError  # not a list of certificates
    return found


def strangers(found, host, asked):
    """Those this Machine did not ask for: [{'id', 'at'}], oldest first."""
    names, since = {host, '*.' + host.split('.', 1)[1]}, dt.datetime.fromisoformat(asked['since'])
    return sorted(({'id': c['pubkey_sha256'], 'at': c['not_before']} for c in found
                   if names & {str(n).lower() for n in c['dns_names']} and c['pubkey_sha256'] not in asked['keys']
                   and not c.get('revoked') and dt.datetime.fromisoformat(c['not_before'].replace('Z', '+00:00')) >= since), key=lambda c: c['at'])


def look(app, host, issued=issued, notice=passkey_notice.notice):
    """One look: what is there now goes to Settings, Apps (machine.app.ai_access.ai_reach), and a new one to the owner's devices."""
    ai_reach.asked_for(app.config, host)  # from here on, also when no answer comes for days
    found = issued(host)
    if app.ai_mcp_host() != host:
        return []  # unpaired, or another name, while it was asked
    asked = ai_reach.asked_for(app.config, host)  # after the answer: one asked for meanwhile is in it
    try:
        odd = strangers(found, host, asked)
    except (KeyError, TypeError, AttributeError) as error:
        raise ValueError from error  # a certificate without its details
    app.ai_cert_strangers = {'host': host, 'at': odd[-1]['at']} if odd else None
    new = list(dict.fromkeys(c['id'] for c in odd if c['id'] not in asked['told']))
    if new:
        LOG.warning('certificates for the address for AIs not asked for here: %d', len(new))
        went = notice(app, TAG, i18n.t('Someone could pose as your address for AIs'),
               i18n.t('A certificate this Machine didn’t ask for exists for {}. Don’t connect AIs there. Run: assistant passkey reset', host), fragment=passkey_notice.PLACE)
        if went:  # else the next look tells it again
            ai_reach.asked_for(app.config, host, told=new)
    return new


def said(app, host):
    """The warning on top of Settings, Apps while a stranger's certificate for this address lasts; '' without one."""
    odd = app.__dict__.get('ai_cert_strangers')
    if not odd or odd['host'] != host:
        return ''
    return i18n.t('Don’t connect AIs for now: since {} someone else has a certificate for your address and could pose as it. '
                  'On your Machine’s computer run {}, then tell us.', timeutil.local_day_text(odd['at']), 'assistant passkey reset')


def run(app, stop):
    """Until stop (Unpair). It never ends by itself."""
    stop.wait(random.uniform(*FIRST))  # nosec B311 - spreads the load, no secret
    while not stop.is_set():
        pause = AGAIN
        try:
            host = app.ai_mcp_host()
            if host:
                look(app, host)
                pause = DAY
        except (OSError, ValueError) as error:
            LOG.info('certificate logs gave no answer error=%s', type(error).__name__)
        except Exception as error:  # noqa: BLE001 - reported (FaultLog), and tried again
            loop_failed(LOG, 'certificate watch', error)
        stop.wait(pause)
