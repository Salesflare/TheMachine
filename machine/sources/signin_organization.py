"""Whether a sign-in belongs to an organization, from what its provider says (Work or Personal at sign-in,
machine/work_or_personal.py)."""
from machine.work_or_personal import CONSUMER_TENANT, TENANT_ID


def organization_of(config, account):
    """Whether the sign-in belongs to an organization, from what its provider says about it with the access it has (no
    other scope): a Microsoft account's tenant (tenant_id; the consumer tenant is not one), a Google account's
    Workspace domain (`hd` in its OpenID user info, which the sign-in's email scope reads). None when unknown."""
    if account.get('service') in ('outlook', 'outlook_calendar'):
        tid = str(account.get('tenant_id') or '').lower()
        return (tid != CONSUMER_TENANT) if TENANT_ID.fullmatch(tid) else None
    try:
        from machine.sources import reading as sources
        info = sources.gog_read(config, account, 'oauth2', 'v2', 'oauth2.userinfo.get', {},
                                'https://www.googleapis.com/auth/userinfo.email')
    except Exception:  # noqa: BLE001 - a hint only: without it the question keeps its plain order
        return None
    return bool(str(info.get('hd') or '').strip()) if isinstance(info, dict) else None
