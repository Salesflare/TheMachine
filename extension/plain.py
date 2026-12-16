"""The extensions' files as the stores get them: without our comments, every line still on its number
(machine/web/comments.py, which the dashboard uses too). A file the scanner isn't sure of fails the build."""
import importlib.util
import pathlib

_SPEC = importlib.util.spec_from_file_location(
    'extension_comments', pathlib.Path(__file__).resolve().parent.parent / 'machine' / 'web' / 'comments.py')
comments = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(comments)


def plain(name, data):
    kind = name.rsplit('.', 1)[-1]
    if kind not in ('js', 'css'):
        return data
    try:
        return comments.without_comments(data.decode('utf-8'), kind).encode('utf-8')
    except comments.Unsure as error:
        raise SystemExit(f'{name}: its comments can\'t be taken out safely: {error}') from error
