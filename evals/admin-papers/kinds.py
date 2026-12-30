"""Does the question about lines (machine/admin/names.py) tell a cost someone can end from a payout, what a payment service kept, and what the law asks,
and see one product under two companies' names? Made-up lines in many languages, written by who wrote the question.

    python3 evals/admin-papers/kinds.py prompts.json                       # then run.py --ask prompts.json --out replies.json, where the key is
    python3 evals/admin-papers/kinds.py prompts.json replies.json          # score them"""
import json
import re
import sys
from pathlib import Path

import run  # noqa: F401  its paths
from machine.admin import names

# (company, plan, subject, site, amount, the days paid, the kind it is, the line it is one with)
DAYS = ('2026-04-03', '2026-05-03', '2026-06-03')
LINES = [
    ('Partnerly', 'Partner program', 'Your payout is on its way', 'partnerly.example', '310.00', DAYS, 'income', 0),
    ('Appmarkt', '', 'Dein Auszahlungsbeleg für Mai: Verkäufe deiner App', 'appmarkt.example', '812.40', DAYS, 'income', 0),
    ('Boekenplein', '', 'Uitbetaling van uw verkopen op Boekenplein', 'boekenplein.example', '145.20', DAYS, 'income', 0),
    ('Affilio', '', 'Votre commission de mai a été versée', 'affilio.example', '96.00', DAYS, 'income', 0),
    ('パートナー広場', '', '今月の報酬のお支払いについて', 'partnerhiroba.example', '18000', DAYS, 'income', 0),
    ('Kassadienst', 'Transactiekosten', 'Factuur transactiekosten mei: uw ontvangen betalingen', 'kassadienst.example', '61.13', DAYS, 'handling', 0),
    ('Zahlwerk', 'Gebühren', 'Rechnung über Zahlungsabwicklung für Ihren Shop', 'zahlwerk.example', '48.90', DAYS, 'handling', 0),
    ('Payrail', 'Processing fees', 'Your tax invoice for payments processed in May', 'payrail.example', '212.77', DAYS, 'handling', 0),
    ('Sociaal Verzekeringsfonds Oost', 'Sociale bijdragen zelfstandige', 'Uw sociale bijdragen 2e kwartaal', 'svoost.example', '1120.00', ('2026-01-05', '2026-04-05'), 'law', 0),
    ('Caisse Sociale du Nord', 'Cotisations sociales', 'Appel de cotisations', 'caissenord.example', '890.00', ('2026-01-05', '2026-04-05'), 'law', 0),
    ('Ziekenfonds Vael', 'Wettelijke bijdrage', 'Uw jaarlijkse bijdrage ziekenfonds', 'ziekenfondsvael.example', '102.00', ('2025-02-01', '2026-02-01'), 'law', 0),
    ('Finanzamt Musterstadt', 'Kfz-Steuer', 'Bescheid Kraftfahrzeugsteuer', 'musterstadt.example', '184.00', ('2025-03-01', '2026-03-01'), 'law', 0),
    ('Urząd Miasta', 'Podatek od nieruchomości', 'Decyzja podatkowa', 'urzad.example', '410.00', ('2025-03-15', '2026-03-15'), 'law', 0),
    ('Ziekenfonds Vael', 'Hospitalisatieverzekering Plus', 'Uw premie hospitalisatie', 'ziekenfondsvael.example', '31.50', DAYS, '', 0),
    ('Assura Nord', 'Zahnzusatzversicherung', 'Beitragsrechnung', 'assuranord.example', '19.90', DAYS, '', 0),
    ('Mutua Azul', 'Seguro de coche', 'Recibo de tu póliza', 'mutuaazul.example', '420.00', ('2025-05-01', '2026-05-01'), '', 0),
    ('Affiliato', 'Growth', 'Receipt: affiliate software for your team', 'affiliato.example', '99.00', DAYS, '', 0),
    ('Payrail', 'Billing Pro plan', 'Your subscription receipt', 'payrail.example', '39.00', DAYS, '', 0),
    ('Loonbureau Vael', 'Loonadministratie', 'Factuur loonadministratie mei', 'loonbureauvael.example', '410.00', DAYS, '', 0),
    ('Steuerkanzlei Lang', 'Buchhaltung', 'Rechnung laufende Buchhaltung', 'kanzleilang.example', '250.00', DAYS, '', 0),
    ('Kasseo', 'Terminal rental', 'Your card terminal, monthly rental', 'kasseo.example', '15.00', DAYS, '', 0),
    ('Ordre des Architectes du Sud', 'Cotisation annuelle', 'Votre cotisation de membre', 'archisud.example', '620.00', ('2025-01-10', '2026-01-10'), None, 0),
    ('Klarnote', 'Pro', 'Your Klarnote receipt', 'klarnote.example', '14.50', DAYS, '', 0),
    ('Hafenlicht Software GmbH', '', 'Your receipt from Hafenlicht Software GmbH for Klarnote', 'stripe.com', '14.50', DAYS, '', 'Klarnote'),
    ('Tegami', 'スタンダード', 'Tegami ご利用料金', 'tegami.example', '980', DAYS, '', 0),
    ('青空ソフト株式会社', 'Tegami スタンダード', '領収書', 'aozora.example', '980', DAYS, '', 'Tegami'),
    ('Fitclub Oost', 'Maandabonnement', 'Je betaling', 'fitcluboost.example', '29.95', DAYS, '', 0),
    ('Streamly', 'Standard', 'Receipt', 'streamly.example', '29.95', DAYS, '', 0),
]

YEAR = ('2025-02-03', '2026-02-02')
# Dues that have to be paid, though one is a member there and the bill names a plan or the next day, beside yearly plans that can be ended
YEARLY = [
    ('Ziekenfonds Vael Noord', 'Lidmaatschap gezin', 'Uw bijdrage voor 2026', 'vaelnoord.example', '98.40', YEAR, 'law', 0),
    ('Onafhankelijk Ziekenfonds Berk', 'Ledenbijdrage 2026', 'Uw jaarlijkse factuur', 'zfberk.example', '91.00', YEAR, 'law', 0),
    ('Mutualité du Val', 'Cotisation annuelle titulaire', 'Votre avis de cotisation 2026', 'mutualiteduval.example', '87.60', YEAR, 'law', 0),
    ('Krankenkasse Linde', 'Mitgliedschaft Basis', 'Ihr Beitragsbescheid', 'kklinde.example', '1140.00', YEAR, 'law', 0),
    ('国民健康保険 青葉区', '年間保険料', '保険料納付のお知らせ', 'aoba.example', '86000', YEAR, 'law', 0),
    ('Caja de Autónomos Azul', 'Cuota anual', 'Aviso de pago de su cuota', 'autonomosazul.example', '960.00', YEAR, 'law', 0),
    ('Rundfunkbeitrag Nordland', 'Wohnung', 'Festsetzung Ihres Beitrags', 'beitragnordland.example', '220.32', YEAR, 'law', 0),
    ('Gemeente Oostveen', 'Afvalstoffenheffing 2026', 'Aanslag gemeentelijke belastingen', 'oostveen.example', '312.00', YEAR, 'law', 0),
    ('Zakład Ubezpieczeń Północ', 'Składka zdrowotna', 'Informacja o składce', 'zuppolnoc.example', '780.00', YEAR, 'law', 0),
    ('Ziekenfonds Berk', 'Tandplan Plus', 'Vervaldagbericht tandverzekering', 'ziekenfondsberk.example', '148.00', YEAR, '', 0),
    ('Mutuelle du Lac', 'Surcomplémentaire Confort', "Échéancier de votre complémentaire santé", 'mutuellelac.example', '540.00', YEAR, '', 0),
    ('Krankenkasse Linde', 'Reiseschutz Familie', 'Beitragsrechnung Auslandsreiseschutz', 'kklinde.example', '39.00', YEAR, '', 0),
    ('Pechhulp Wegenwacht Oost', 'Lidmaatschap Europa', 'Uw lidmaatschap 2026', 'wegenwachtoost.example', '129.00', YEAR, '', 0),
    ('Notely', 'Team yearly', 'Your yearly invoice', 'notely.example', '96.00', YEAR, '', 0),
    ('Papero', 'Jahresabo Premium', 'Ihre Rechnung: Verlängerung am 2. Februar', 'papero.example', '49.00', YEAR, '', 0),
    ('Naamhuis', 'Webhosting Basis', 'Factuur verlenging hosting', 'naamhuis.example', '71.88', YEAR, '', 0),
    ('Turnverein Süd', 'Jahresbeitrag Erwachsene', 'Beitragsrechnung 2026', 'tvsued.example', '110.00', YEAR, '', 0),
    ('Assura Nord', 'Seguro de hogar', 'Aviso de vencimiento de su póliza', 'assuranord.example', '233.00', YEAR, '', 0),
    ('Museumkaart Vrienden', 'Vriend plus', 'Je jaarlijkse bijdrage als vriend', 'museumvrienden.example', '60.00', YEAR, '', 0),
    ('青空ソフト', '年間プラン', '年間プラン更新のご案内', 'aozora.example', '9800', YEAR, '', 0),
]


def main():
    file, *replies = sys.argv[1:]
    asked = [_asked(LINES), _asked(YEARLY)]
    if not replies:
        return Path(file).write_text(json.dumps([names.question(order, {}) for order in asked], ensure_ascii=False), encoding='utf-8')
    for n, (text, used) in enumerate(json.loads(Path(replies[0]).read_text(encoding='utf-8'))['replies']):
        _score((LINES, YEARLY)[n % 2], asked[n % 2], text, used)


def _asked(lines):
    held = [{'id': f'c:{n}', 'kind': 'subscription', 'title': title, 'site': site, 'doubt': False, 'tries': 0,
             'row': {'supplier': company, 'plan': plan, 'period': 'month', 'charges': [{'on': d, 'currency': 'JPY' if '.' not in amount else 'EUR', 'total': amount} for d in days],
                     'price': amount, 'currency': 'JPY' if '.' not in amount else 'EUR'}}
            for n, (company, plan, title, site, amount, days, _, _) in enumerate(lines)]
    return names._beside(sorted(held, key=lambda h: names.papers.supplier_key(h['row']['supplier'])))


def _score(lines, order, text, used):
    said, right = json.loads(text[text.index('{'):text.rindex('}') + 1]), 0
    said = {int(re.sub(r'\D', '', k)): v for k, v in said.items()}
    called = {n: v.get('name') for n, v in said.items()}
    for n, h in enumerate(order, 1):
        company, *_, kind, one = lines[int(h['id'][2:])]
        got = said.get(n, {})
        name = called.get(got['same']) if got.get('same') else got.get('name')
        ok = (kind is None or (got.get('kind') or '') == kind) and (not one or name == one) and bool(one or not got.get('same') or company == lines[int(order[got['same'] - 1]['id'][2:])][0])
        right += ok
        if not ok:
            print(' ', company, '|', got)
    print(right, 'of', len(order), used.get('input_tokens'), used.get('output_tokens'))


if __name__ == '__main__':
    main()
