"""An answer a whole channel may read, written only from what everyone in it may see."""


def answer(app, job):
    """{'text', 'sources'}, or None when there is none: the question is then answered privately. Asked only while
    job['audience']['safe'] is true. Not built yet: always None."""
    return None
