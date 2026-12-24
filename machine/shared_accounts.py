"""What an account says of a connector a Fleet shares: whose sign-in it is (machine/fleet/shared_connectors.py has the rest)."""

LAYER = 0  # plain code over one account of the config (a leaf)


def intercom_signin(account):
    return account.get('service') == 'intercom' and bool(account.get('intercom_oauth') or account.get('reply_credential'))


def received(account):
    """A connector that came from a Fleet grant: someone else's sign-in. The owner's own one that they share with a
    Fleet (shared.origin) is not: it stays theirs to reconnect."""
    shared = account.get('shared')
    return bool(shared) and not (isinstance(shared, dict) and shared.get('origin'))
