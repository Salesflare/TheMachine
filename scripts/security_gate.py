"""Require a fresh Aikido release scan before signing a maintained release.

Install the official @aikidosec/ci-api-client and configure its API key locally.
The key belongs in the client's protected config, never in command arguments.
"""
import json
import shutil
import subprocess


def require_release_scan(repository, commit, *, cwd=None):
    client = shutil.which('aikido-api-client')
    if not client:
        raise RuntimeError('Install and configure the Aikido CI client before shipping this commit.')
    print(f'Aikido release scan: {repository} at {commit[:12]} (block high and critical risks).')
    try:
        result = subprocess.run(
            [client, 'scan-release', repository, commit,
             '--minimum-severity-level', 'HIGH', '--fail-on-sast-scan',
             '--fail-on-iac-scan', '--fail-on-secrets-scan', '--json'],
            cwd=cwd, capture_output=True, text=True, timeout=1800,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise RuntimeError('Aikido scan could not finish; nothing may ship.') from error
    try:
        report = json.loads(result.stdout)
    except (ValueError, TypeError) as error:
        raise RuntimeError('Aikido returned no valid scan receipt; nothing may ship.' + _client_said(result)) from error
    if not isinstance(report, dict):
        raise RuntimeError('Aikido returned no valid scan receipt; nothing may ship.' + _client_said(result))
    if result.returncode != 0 or report.get('gate_passed') is not True:
        raise RuntimeError('Aikido release gate did not pass; review its CI scan results before shipping.'
                           + _breakdown(report) + _client_said(result)
                           + f'\n  The findings: Aikido, {repository}, the release gate on commit {commit[:7]}.')
    print('Aikido release gate passed.')
    return report


def _breakdown(report):
    """The scan's counts above zero, per kind ("sast: 1 critical, 1 medium"): only what the client's receipt says."""
    kinds = report.get('issue_breakdown')
    lines = []
    for kind, counts in (kinds.items() if isinstance(kinds, dict) else ()):
        found = [f'{n} {level}' for level in ('critical', 'high', 'medium', 'low')
                 if isinstance(counts, dict) and isinstance(n := counts.get(level), int) and n > 0]
        if found:
            lines.append(f'\n  {kind}: ' + ', '.join(found))
    return '\n  Found (all levels; only high and critical block):' + ''.join(lines) if lines else ''


def _client_said(result):
    """The client's own error (a rotated key, an unknown repository): its last lines, never the key itself."""
    said = (result.stderr or '').strip()[-600:]
    return f'\n  The client said: {said}' if said else ''
