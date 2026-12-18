"""What the dashboard posts to the control plane on its own host (/_machine/*, the cloud's cloud/web), not to this
Machine's api/action: the tests that list the dashboard's app actions (test_owner_boundary, test_app_mixins) leave
those out."""
import re


def without_control_plane(page):
    """The page without the action:'x' bodies the dashboard posts to the control plane on its own host (/_machine/*, cloud/web), not to
    this Machine: those of a fetch of a /_machine/ URL, or of a call to a function that fetches one or passes its body on to one. Only
    a body written right in such a call counts; anything else stays an app action."""
    defs = {m[1]: m[2] for m in re.finditer(r"^(?:async )?function (\w+)\(([^\n]*(?:\n[ \t][^\n]*)*)", page, re.M)}
    calls = {name for name, text in defs.items() if "fetch('/_machine/" in text}
    while True:
        more = {name for name, text in defs.items() if name not in calls and any(re.search(rf"\b{c}\(", text) for c in calls)}
        if not more:
            break
        calls |= more
    # a body written right in a fetch of a /_machine/ URL: fetch('/_machine/billing',{...,body:JSON.stringify({action:'resume'})})
    page = re.sub(r"(\bfetch\('/_machine/[a-z_/]*',\{(?:[^{}]|\{[^{}]*\})*?body:JSON\.stringify\(\{)action:'[a-z_]+'", r"\1", page)
    if not calls:
        return page
    return re.sub(rf"\b((?:{'|'.join(sorted(calls))})\((?:'[a-z_]+',)?\{{)action:'[a-z_]+'", r"\1", page)
