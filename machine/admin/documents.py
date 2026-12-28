"""Vouchers, inspections and certificates on the Admin page: what counts until a day. Rows of admin_contracts of the kind
'document', worked out by rows.py from what the reader found (papers.py); the one that ends first on top."""
import datetime as dt
import json

SEEN_DAYS = 1100  # one without a last day is shown this long after its last message


def section(db, today, limit):
    """{rows, n, more}: the ones that still count."""
    since = (dt.date.fromisoformat(today) - dt.timedelta(days=SEEN_DAYS)).isoformat()
    out = []
    for r in db.execute("SELECT id,said FROM admin_contracts WHERE kind='document' AND (ends_on IS NULL OR ends_on>=?) ORDER BY ends_on IS NULL,ends_on LIMIT ?", (today, 5 * limit)):
        row = json.loads(r['said'])
        if row.get('canceled') or 'docs' in row.get('hide', ()) or not row.get('ends') and row['papers'][-1]['at'] < since:
            continue
        out.append({'id': r['id'], 'name': row.get('plan') or row.get('supplier'), **{k: row[k] for k in ('document', 'supplier', 'plan', 'number', 'ends', 'price', 'currency', 'papers', 'side', 'side_by') if row.get(k)}})
    return {'rows': out[:limit], 'n': len(out), 'more': False}
