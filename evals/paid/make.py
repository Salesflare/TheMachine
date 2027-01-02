"""The made-up Admin of this eval: 30 suppliers, 14 months, three currencies. Writes admin.json, the same each time. Every name is invented.

    python3 evals/paid/make.py"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOW = '2027-01-02T10:00:00+01:00'
MONTHS = [f'{m // 12}-{m % 12 + 1:02}' for m in range(2025 * 12 + 10, 2026 * 12 + 12)]  # November 2025 to December 2026
RATES = {'EUR': '1', 'USD': '1.10', 'GBP': '0.85', 'CHF': '0.95', 'SEK': '11.2', 'PLN': '4.3'}
# name, what it sells (the plan or the thing), who pays, currency, first amount, how much it grows or differs, every n months (0: bought now and then), the day, whether a receipt or only an invoice comes
SUPPLIERS = [
    ('Nimbulo', 'Cloud servers', 'work', 'USD', 212.40, 'usage', 1, 3, 'receipt'),
    ('Rackline', 'Dedicated machine AX-4', 'work', 'EUR', 54.90, 'flat', 1, 11, 'receipt'),
    ('Kestrelbox', 'Managed Postgres databases', 'work', 'USD', 89.00, 'flat', 1, 8, 'receipt'),
    ('Ostrandia', 'Website hosting, business plan', 'work', 'EUR', 143.00, 'flat', 12, 19, 'invoice'),
    ('Voxmere', 'Virtual servers in Frankfurt', 'work', 'EUR', 31.20, 'usage', 1, 1, 'invoice'),
    ('Dunvarra', 'Domain names', 'work', 'USD', 14.20, 'flat', 6, 22, 'receipt'),
    ('Quillmind', 'AI model API credits', 'work', 'USD', 160.00, 'usage', 1, 14, 'receipt'),
    ('Parlanto', 'Speech to text API', 'work', 'USD', 41.50, 'usage', 1, 17, 'receipt'),
    ('Scribewell', 'AI writing assistant Pro', 'personal', 'USD', 20.00, 'flat', 1, 6, 'receipt'),
    ('Framewick', 'Design app, 3 seats', 'work', 'USD', 45.00, 'flat', 1, 25, 'receipt'),
    ('Lodestar Ledger', 'Bookkeeping software', 'work', 'EUR', 39.00, 'rise', 1, 2, 'receipt'),
    ('Hartwin & Moss', 'Accountant, monthly work', 'work', 'EUR', 245.00, 'flat', 1, 28, 'invoice'),
    ('Peregrine Legal', 'Legal advice', 'work', 'GBP', 620.00, 'now', 0, 9, 'invoice'),
    ('Tessaly', 'Team chat', 'work', 'USD', 36.25, 'flat', 1, 12, 'receipt'),
    ('Mailferry', 'Email sending service', 'work', 'USD', 35.00, 'flat', 1, 20, 'receipt'),
    ('Bramble Desk', 'Shared office, 2 desks', 'work', 'EUR', 480.00, 'flat', 1, 1, 'receipt'),
    ('Volt & Vane', 'Electricity', 'personal', 'EUR', 118.00, 'season', 1, 15, 'receipt'),
    ('Clearbrook', 'Drinking water', 'personal', 'EUR', 74.60, 'flat', 3, 21, 'receipt'),
    ('Telvanta', 'Mobile phone contract', 'personal', 'EUR', 25.00, 'flat', 1, 7, 'receipt'),
    ('Fibrelle', 'Internet at home', 'personal', 'EUR', 52.50, 'rise', 1, 5, 'receipt'),
    ('Nordhaven Insurance', 'Car insurance', 'personal', 'EUR', 612.30, 'flat', 12, 16, 'receipt'),
    ('Streamo', 'Films and series, Family', 'personal', 'EUR', 17.99, 'rise', 1, 18, 'receipt'),
    ('Tunely', 'Music streaming', 'personal', 'GBP', 10.99, 'flat', 1, 23, 'receipt'),
    ('Ironwood Gym', 'Gym membership', 'personal', 'EUR', 34.90, 'flat', 1, 2, 'receipt'),
    ('Harbour Press', 'Newspaper, digital', 'personal', 'GBP', 12.00, 'flat', 1, 27, 'receipt'),
    ('Railio', 'Train tickets', 'work', 'EUR', 64.00, 'now', 0, 10, 'receipt'),
    ('Aerovane', 'Flight tickets', 'work', 'EUR', 231.00, 'now', 0, 13, 'receipt'),
    ('Casa Lumen', 'Hotel nights', 'work', 'GBP', 164.00, 'now', 0, 14, 'receipt'),
    ('Stridewell', 'Running shoes and clothes', 'personal', 'EUR', 89.95, 'now', 0, 24, 'receipt'),
    ('Pine & Paper', 'Office supplies', 'work', 'EUR', 42.80, 'now', 0, 26, 'receipt'),
]


def made():
    dice, out = random.Random(20270102), []
    for name, sells, side, currency, first, how, every, day, role in SUPPLIERS:
        paid = []
        for n, month in enumerate(MONTHS):
            if every and n % every != (day % every) or not every and dice.random() > .42:
                continue
            amount = {'flat': first, 'rise': first * (1.12 if n >= 8 else 1), 'usage': first * (1 + n * .035) * dice.uniform(.9, 1.12), 'season': first * (1.5 if month[5:] in ('11', '12', '01', '02') else .8),
                      'now': first * dice.uniform(.5, 1.9)}[how]
            paid.append([f'{month}-{day:02}', f'{amount:.2f}'])
        out.append({'name': name, 'sells': sells, 'paid_by': side, 'currency': currency, 'repeats': {0: 'now and then', 1: 'month', 3: 'quarter', 6: 'half year', 12: 'year'}[every], 'proof': role, 'payments': paid})
    return {'now': NOW, 'rates': RATES, 'suppliers': out}


if __name__ == '__main__':
    (HERE / 'admin.json').write_text(json.dumps(made(), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
