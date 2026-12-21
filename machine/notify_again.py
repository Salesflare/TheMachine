"""Which `deliveries` rows a to-do's next notification may queue again. A leaf: it imports nothing.

A row is cancelled when its to-do closed or snoozed before it went. Once the owner reopens the to-do, a cancelled row
that had a message (`message_id`) is the to-do's notification like any sent one: its run getting stuck, its new result
or its return from Later queues it again. Without this, the to-do sat silent from then on: its card said Needs your
help and nothing told the owner. A cancelled row without a message stays cancelled: some to-dos are quiet on purpose
(a Machine's own quiet card, one closed by itself), and they never had a notification to bring back."""

LAYER = 0  # a leaf: SQL conditions on deliveries rows

_SHOWN = "(status='cancelled' AND message_id IS NOT NULL)"
# Any next notification: one already queued takes the newer state too
AGAIN = f"(status IN ('queued','sent','uncertain') OR {_SHOWN})"
# One more return from Later: a queued one is still on its way and stays as it is
RETURN = f"(status IN ('sent','uncertain') OR {_SHOWN})"
