"""The owner's consent page for a connecting AI (GET /oauth/authorize): on the dashboard behind the owner's sign-in
(machine.app.ai_access.ai_consent_page) and at the address for AIs with a passkey (passkey_consent.py). Out of machine/ai_access.py, which
keeps the request, the grant and the refusal pages."""
import html

from machine import ai_access
import i18n


CONSENT_STYLE = """body{font:16px/1.5 system-ui,-apple-system,sans-serif;margin:0;background:#f6f5f2;color:#1d1c1a}
main{max-width:30em;margin:2em auto;padding:0 16px}h1{font-size:1.4em;line-height:1.25}
fieldset{border:1px solid #d8d5ce;border-radius:10px;margin:1em 0;padding:.6em 1em}legend{font-weight:600;padding:0 .3em}
label{display:block;margin:.35em 0}label.pick{display:flex;gap:.6em;align-items:flex-start;margin:.5em 0}
input{accent-color:#4e6b34}label.pick input{width:18px;height:18px;flex:none;margin:3px 0 0}label.pick b{display:block;font-weight:600}
label.pick small{display:block;color:#5d5a54;font-size:.92em;line-height:1.4}details{font-size:.92em;color:#5d5a54;margin:.6em 0 .2em}
fieldset .only{margin:.35em 0}details summary{cursor:pointer}details ul{margin:.4em 0 0;padding-left:1.2em}details li{margin:.25em 0}.warn{background:#fff3d6;border-radius:8px;padding:.6em .8em}.where{color:#5d5a54;font-size:.92em}
.row{display:flex;gap:.6em;margin-top:1.4em}button{font:inherit;padding:.6em 1.2em;border-radius:999px;border:1px solid #1d1c1a;background:#fff;cursor:pointer}
button.go{background:#1d1c1a;color:#fff}select{font:inherit;padding:.3em}
@media (prefers-color-scheme:dark){body{background:#171614;color:#eeebe4}fieldset,.msg{border-color:#3a3833}.where{color:#aaa59b}
.warn{background:#3b2f12}button{background:#24221f;color:#eeebe4;border-color:#eeebe4}button.go{background:#eeebe4;color:#171614}
select{background:#24221f;color:#eeebe4;border:1px solid #3a3833;border-radius:6px;color-scheme:dark}
input{accent-color:#bccba8}label.pick small,details{color:#aaa59b}}
"""


def page(req, issuer, csrf, areas, lang=None, script=''):
    """GET /oauth/authorize, the owner's own page: who wants in, and what they may do, for how long (EXPIRY_DEFAULT to
    start with). Messages is a box of its own, never ticked to start with. Nothing in the request fills it in beyond
    the scope's Read & edit: a link can't pick Messages, an area or a time for the owner. script: the page at the
    address for AIs (machine/web/passkey_consent.py), where that script sends the choice with a passkey and no form
    is posted."""
    t = lambda text, *a: html.escape(i18n.t(text, *a, lang=lang))
    name, verified, where = ai_access.label({'name': req['name']}, req['redirect_uri'])
    level = 'draft' if 'draft' in (req.get('scope') or '').split() else 'read'
    picked, expiry = 'both', ai_access.EXPIRY_DEFAULT
    hidden = ''.join(f'<input type="hidden" name="{k}" value="{html.escape(str(req.get(v) or ""))}">'
                     for k, v in (('client_id', 'client_id'), ('redirect_uri', 'redirect_uri'), ('state', 'state'),
                                  ('code_challenge', 'challenge'), ('scope', 'scope'), ('resource', 'resource')))
    hidden += f'<input type="hidden" name="csrf" value="{html.escape(csrf)}">' if not script else ''
    said = (f'<p class="warn" id="said" hidden data-working="{t("Follow your browser’s steps…")}" data-failed="{t("Not connected. Try again.")}"'
            f' data-expired="{t("This page expired. Connect again from your AI.")}"></p><script src="{html.escape(script)}"></script>') if script else ''
    only = ai_access.UPLOAD_SCOPE == req.get('scope')  # the coding chat uploader's own sign-in: nothing to pick but how long
    area = '<input type="hidden" name="area" value="both">' if only else ''
    if not only and len(areas) > 1:
        area = (f'<fieldset><legend>{t("What it can see")}</legend>'
                + ''.join(f'<label class="pick"><input type="radio" name="area" value="{k}"{" checked" if k == picked else ""}><span>{t(ai_access.AREA_WORDS[k])}</span></label>'
                          for k in ai_access.AREAS) + '</fieldset>')
    elif not only:  # accounts in one area only: it sees both, also what comes later (machine.app.ai_access.ai_area_given), so that is said and sent
        area = (f'<fieldset><legend>{t("What it can see")}</legend><input type="hidden" name="area" value="both">'
                f'<p class="only">{t(ai_access.AREA_WORDS["both"])}</p></fieldset>')
    who = (t('{} wants to connect to your Machine', name) if verified else t('An AI that calls itself “{}” wants to connect to your Machine', name))
    note = '' if verified else f'<p class="warn">{t("The Machine can’t check who this is. Connect only if you just started this yourself.")}</p>'
    expiries = ''.join(f'<option value="{k}"{" selected" if k == expiry else ""}>{t(v)}</option>' for k, v in ai_access.EXPIRY_WORDS.items())
    return f"""<!doctype html><html lang="{html.escape(lang or 'en')}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="same-origin"><title>{t('Connect an AI')}</title><style>{CONSENT_STYLE}</style><main><h1>{who}</h1><p class="where">{t('After you choose, you go back to {}.', where)}</p>{note}
<form method="post" action="{html.escape(ai_access.AUTHORIZE)}">{hidden}
<fieldset><legend>{t('What it can do')}</legend>{f'<input type="hidden" name="level" value="read"><p class="only">{t("Only add your Claude Code and Codex chats from that computer, as notes only you see. It can’t read anything.")}</p></fieldset>' if only else f'''
<label class="pick"><input type="radio" name="level" value="read"{' checked' if level == 'read' else ''}><span><b>{t('Read')}</b><small>{t('To-dos, promises, team briefs, skills and people')}</small></span></label>
<label class="pick"><input type="radio" name="level" value="draft"{' checked' if level == 'draft' else ''}><span><b>{t('Read & edit')}</b><small>{t('Also changes to-dos, promises, routines and the Graph')}</small></span></label>
<label class="pick"><input type="checkbox" name="messages" value="on"><span><b>{t('Messages')}</b><small>{t('Email, chats, meeting notes and documents, and what you bought and pay for, read and search')}</small></span></label>
<details><summary>{t('What’s included')}</summary><ul>
<li>{t('Read: your to-dos, promises, team briefs, active skills and the people in your Graph.')}</li>
<li>{t('Read & edit: also add to-dos and drafts that wait for you, change to-dos and promises as their buttons do, move to-dos between Work and Personal, pause or resume routines, and make Graph changes you can undo')}</li>
<li>{t('Read & edit can also add private to-do notes and hand off a to-do to Codex or Claude Code when you ask.')}</li>
<li>{t('Messages: also read and search your email, chats, meeting notes and documents. Its Graph changes then wait for your OK.')}</li></ul></details></fieldset>'''}
{area}<fieldset><legend>{t('For how long')}</legend><select name="expiry">{expiries}</select></fieldset>
<p class="where">{t('Nothing is sent unless you press Send.')} {t('You can change this, see everything it does, or turn it off in Settings, Apps, Connected AIs.')}</p>
<div class="row"><button class="go" name="choice" value="connect">{t('Connect')}</button><button name="choice" value="cancel">{t('Cancel')}</button></div>
</form>{said}</main></html>"""
