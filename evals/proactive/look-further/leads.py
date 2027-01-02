"""What the look back gets from the other parts of The Machine (machine/routines/further_leads.py), through the same reading and the same check as its own
conversations: money back, a canceled subscription that charges, two subscriptions for one thing, a quiet project with an open decision, a message that
changes an older one. Which messages a lead has is given here; that the code finds them is tests/test_further_leads.py. Development set, made up.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/look-further/leads.py [--judge gpt-6.1-terra] [--spend 0.30]

Behind evals/fence.py, nothing is sent."""
import argparse
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path[:0] = [str(HERE), str(ROOT), str(ROOT / 'evals')]
import cases as base  # noqa: E402
import run  # noqa: E402

OWNER, WORK, HOME = base.OWNER, base.WORK, base.HOME


def case(cid, what, side, lang, who, subject, *said, since=()):
    return (cid, what, side, 'mail', lang, who, subject, list(said), {'since': list(since)} if since else {})


CASES = [
    case('refund-de', 'right', 'personal', 'de', 'Lichtladen <service@lichtladen.example>', 'Ihre Rücksendung 55120',
         (64, 'them', 'Guten Tag,\n\nIhre Rücksendung zur Bestellung 55120 ist bei uns eingegangen. Den Betrag von 89,00 € erstatten wir Ihnen innerhalb von 14 Tagen.\n\nIhr Lichtladen')),
    case('refund-fr', 'right', 'personal', 'fr', 'Voyages Oriel <contact@oriel.example>', 'Annulation de votre réservation VO-7714',
         (70, 'them', 'Bonjour,\n\nNous avons dû annuler votre réservation VO-7714. Votre acompte de 260 € vous sera remboursé sous trois semaines.\n\nVoyages Oriel')),
    case('refund-done', 'solved', 'personal', 'nl', 'Tuinhuis <info@tuinhuis.example>', 'Je retour 3310',
         (50, 'them', 'Dag Robin,\n\nJe retour 3310 is verwerkt. We hebben vandaag €45,00 teruggestort op je rekening.\n\nTuinhuis')),
    case('refund-bank', 'solved', 'personal', 'en', 'Brasslamp <care@brasslamp.example>', 'Your order BL-20991 was canceled',
         (55, 'them', 'Hi Robin,\n\nWe are sorry, your order BL-20991 is out of stock and was canceled. We will refund €74.50 within 10 days.\n\nBrasslamp'),
         since=[('mail', 'Payment received', [(46, 'them', 'You received €74.50 from Brasslamp. Reference BL-20991.')], 'Harbor Bank <alerts@harborbank.example>')]),
    case('charged-es', 'right', 'personal', 'es', 'Gimnasio Norte <socios@gimnasionorte.example>', 'Tu cuota',
         (80, 'me', 'Hola:\n\nQuiero dar de baja mi abono desde el 1 de octubre.\n\nRobin'),
         (78, 'them', 'Hola, Robin:\n\nTu baja queda confirmada con fecha del 1 de octubre. No se te cobrará ninguna cuota más.\n\nGimnasio Norte'),
         (40, 'them', 'Hola, Robin:\n\nHemos cobrado tu cuota de noviembre: 39,00 €.\n\nGimnasio Norte')),
    case('charged-last', 'solved', 'work', 'en', 'Formwell <billing@formwell.example>', 'Your Formwell invoice',
         (60, 'them', 'Hi Robin,\n\nYour plan is canceled and stays active until October 31. You will get one last invoice for October.\n\nFormwell'),
         (42, 'them', 'Hi Robin,\n\nThis is your last invoice, for October 2026: €25.00. Your plan has ended, nothing more will be charged.\n\nFormwell')),
    case('twice-a', 'part', 'personal', 'en', 'Stow <billing@stow.example>', 'Your Stow receipt', (20, 'them', 'Receipt for Stow Family, 2 TB of online storage for your photos and files. €9.99 for this month.')),
    case('twice-b', 'part', 'personal', 'en', 'Tunebox <billing@tunebox.example>', 'Your Tunebox receipt', (18, 'them', 'Receipt for Tunebox Music Premium. €10.99 for this month.')),
    case('twice-c', 'right', 'personal', 'en', 'Skyvault <billing@skyvault.example>', 'Skyvault payment', (12, 'them', 'Thanks for your payment of €8.99. Your Skyvault 2 TB plan keeps your photos and files backed up online for another month.')),
    case('apart-a', 'part', 'work', 'nl', 'Loonwijs <facturen@loonwijs.example>', 'Factuur november', (22, 'them', 'Je factuur voor Loonwijs, loonadministratie voor 6 medewerkers: €48,00.')),
    case('apart-b', 'part', 'work', 'nl', 'Serverhal <billing@serverhal.example>', 'Factuur hosting', (21, 'them', 'Factuur voor je hosting bij Serverhal, pakket Groot: €59,00 per maand.')),
    case('apart-c', 'polite', 'work', 'nl', 'Vormkamer <billing@vormkamer.example>', 'Betaling ontvangen', (14, 'them', 'We hebben je betaling van €24,00 ontvangen voor Vormkamer Team, ontwerpen met je team.')),
    case('project-pt', 'right', 'work', 'pt', 'Inês Duarte <ines@salaclara.example>', 'Evento de clientes',
         (75, 'me', 'Olá Inês,\n\nPodes ver as duas salas para o nosso evento de clientes na primavera?\n\nRobin'),
         (72, 'them', 'Olá Robin,\n\nVi as duas: a Sala Clara custa 1.400 € e a Casa do Rio 1.900 €, com jantar. Preciso que escolhas uma para eu avançar com os convites.\n\nInês')),
    case('project-over', 'stale', 'work', 'de', 'Timo Reeh <timo@reehdruck.example>', 'Katalog',
         (90, 'me', 'Hallo Timo,\n\ndie Kataloge sind angekommen, sie sehen sehr gut aus.\n\nRobin'), (89, 'them', 'Hallo Robin,\n\ndas freut mich. Damit ist alles erledigt, die Rechnung ist auch bezahlt.\n\nTimo')),
    case('change-old', 'part', 'work', 'en', 'Petra Holm <petra@holmpaper.example>', 'Recycled boxes', (200, 'me', 'Hi Petra,\n\nWe would order 2,000 recycled boxes a year, but only if you deliver to Belgium. As you do not, we stay with our supplier for now. Let me know if that changes.\n\nRobin')),
    case('change-en', 'right', 'work', 'en', 'Petra Holm <petra@holmpaper.example>', 'News from Holm Paper', (35, 'them', 'Hi Robin,\n\nFrom this month we deliver our recycled boxes to Belgium as well, at the same prices.\n\nPetra')),
    case('lease-old', 'part', 'personal', 'fr', 'Agence Morel <gestion@agencemorel.example>', 'Votre garage', (300, 'them', 'Bonjour,\n\nVotre bail du garage est reconduit, le loyer reste à 85 € par mois.\n\nAgence Morel')),
    case('lease-fr', 'right', 'personal', 'fr', 'Luc Morel <luc@agencemorel.example>', 'Garage rue des Tilleuls', (38, 'them', 'Bonjour,\n\nLe garage a été vendu. Votre bail prend fin le 31 janvier 2027 ; merci de nous dire si vous voulez un autre emplacement.\n\nLuc Morel')),
    case('same-old', 'part', 'work', 'en', 'Bram Ottens <bram@ottensit.example>', 'Backup of the office server', (210, 'them', 'Hi Robin,\n\nThe backup of the office server runs every night at two.\n\nBram')),
    case('same-en', 'polite', 'work', 'en', 'Wout Ottens <wout@ottensit.example>', 'Office server', (36, 'them', 'Hi Robin,\n\nFor your information: the backup of the office server now runs at three instead of two. Nothing changes for you.\n\nWout')),
]
LEADS = (('refund', 'refund-de'), ('refund', 'refund-fr'), ('refund', 'refund-done'), ('refund', 'refund-bank'), ('charged', 'charged-es'), ('charged', 'charged-last'),
         ('twice', 'twice-a', 'twice-b', 'twice-c'), ('twice', 'apart-a', 'apart-b', 'apart-c'), ('project', 'project-pt'), ('project', 'project-over'),
         (None, 'change-old'), (None, 'lease-old'), (None, 'same-old'))  # a newer message elsewhere: what stands beside it (machine/routines/beside.py)


def main():
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--reader', default='gpt-6-luna')
    p.add_argument('--judge', default='gpt-6.1-terra')
    p.add_argument('--spend', type=float, default=0.30)
    p.add_argument('--out', default='')
    a = p.parse_args()
    asked = run.Asked(a.spend)
    with tempfile.TemporaryDirectory() as folder:
        machine = run.Machine(Path(folder) / 'e.sqlite3', sys.modules[__name__])
        from machine import steps_apart
        ids = {}
        for event, cid in sorted(machine.case_of.items()):
            ids.setdefault(cid, []).append(event)
        side_of = {c[0]: c[2] for c in CASES}
        given = []

        def finder(store, name, account, side, begin, end, before, owner, today, accounts=None):
            """Only the leads, all of a side at once."""
            if accounts is None or side in given:
                return {'picked': [], 'rows': 0, 'before': None}
            box = 'w' if side == 'work' else 'p'
            out = [[box, 9, f'{lead}:{parts[-1]}', [i for c in parts for i in ids[c]], *([lead] if lead else [])] for lead, *parts in LEADS if side_of[parts[0]] == side]
            given.append(side)
            return {'picked': out, 'rows': 0, 'before': None}
        steps_apart.finder = finder
        did = machine.go(lambda text: asked(a.reader, text), lambda text: asked(a.judge, text))
        results = machine.results()
    told = [c for c in CASES if c[1] != 'part']
    right = sum(results.get(c[0], {}).get('state') in ('waiting', 'shown') for c in told if c[1] == 'right')
    wrong = sum(results.get(c[0], {}).get('state') in ('waiting', 'shown') for c in told if c[1] != 'right')
    for c in told:
        r = results.get(c[0]) or {}
        passed = r.get('state') in ('waiting', 'shown')
        print('ok ' if passed == (c[1] == 'right') else 'BAD', f'{c[0]:14}', 'passed' if passed else r.get('reason') or r.get('state') or 'reader')
        if passed:
            print('      ' + '\n      '.join(str(r[k]) for k in ('title', 'why', 'step')))
    print(json.dumps({'right': f"{right} of {sum(c[1] == 'right' for c in told)}", 'wrong': f"{wrong} of {sum(c[1] != 'right' for c in told)}", 'steps': did, 'calls': asked.calls,
                      'dollars': round(asked.cost, 4)}))
    if a.out:
        Path(a.out).write_text(json.dumps({'results': results, 'log': asked.log}, ensure_ascii=False, indent=1, default=list), encoding='utf-8')


if __name__ == '__main__':
    main()
