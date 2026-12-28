"""A long count reads in short turns: a connection for one page, then as long a pause without one, so the app's own work goes between."""
import contextlib
import time

LAYER = 0  # a leaf: it is handed the connect


@contextlib.contextmanager
def turn(connect):
    started = time.monotonic()
    with connect() as db:
        yield db
    time.sleep(min(time.monotonic() - started, 0.2))
