#!/usr/bin/env python3
"""Euro foreign exchange reference rates, every working day since 1999, from the European Central Bank.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, io, re, sys, time, urllib.request, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip'
raw = ROOT / 'archive' / 'eurofxref-hist.zip'
NAMES = {'USD': 'US dollar', 'JPY': 'Japanese yen', 'BGN': 'Bulgarian lev', 'CYP': 'Cypriot pound', 'CZK': 'Czech koruna', 'DKK': 'Danish krone', 'EEK': 'Estonian kroon', 'GBP': 'British pound', 'HUF': 'Hungarian forint', 'LTL': 'Lithuanian litas', 'LVL': 'Latvian lats', 'MTL': 'Maltese lira', 'PLN': 'Polish zloty', 'ROL': 'Romanian leu (before July 2005)', 'RON': 'Romanian leu', 'SEK': 'Swedish krona', 'SIT': 'Slovenian tolar', 'SKK': 'Slovak koruna', 'CHF': 'Swiss franc', 'ISK': 'Icelandic krona', 'NOK': 'Norwegian krone', 'HRK': 'Croatian kuna', 'RUB': 'Russian rouble', 'TRL': 'Turkish lira (before 2005)', 'TRY': 'Turkish lira', 'AUD': 'Australian dollar', 'BRL': 'Brazilian real', 'CAD': 'Canadian dollar', 'CNY': 'Chinese yuan', 'HKD': 'Hong Kong dollar', 'IDR': 'Indonesian rupiah', 'ILS': 'Israeli shekel', 'INR': 'Indian rupee', 'KRW': 'South Korean won', 'MXN': 'Mexican peso', 'MYR': 'Malaysian ringgit', 'NZD': 'New Zealand dollar', 'PHP': 'Philippine peso', 'SGD': 'Singapore dollar', 'THB': 'Thai baht', 'ZAR': 'South African rand'}
if '--offline' not in sys.argv:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: body = urllib.request.urlopen(req, timeout=120).read(); break
        except OSError as e:
            if i == 4 or 400 <= getattr(e, 'code', 500) < 500: raise
            time.sleep(10 * (i + 1))
    raw.write_bytes(body)
with zipfile.ZipFile(raw) as z: rows = list(csv.reader(io.StringIO(z.read('eurofxref-hist.csv').decode())))
head = [h.strip() for h in rows[0]]; cur = [h for h in head[1:] if h]
assert head[0] == 'Date' and not set(cur) - set(NAMES) and set(NAMES) <= set(cur), sorted(set(cur) ^ set(NAMES))   # a new currency needs a name
days = {}
for r in rows[1:]:
    d = r[0].strip(); assert re.fullmatch(r'\d{4}-\d\d-\d\d', d) and d not in days, d
    v = dict(zip(head[1:], (x.strip() for x in r[1:])))
    days[d] = ['' if v[c] in ('N/A', '') else v[c] for c in cur]
    assert all(x == '' or float(x) > 0 for x in days[d]), d
D = sorted(days); assert D[0] == '1999-01-04' and len(D) >= 7165 and all(days[D[-1]][cur.index(c)] for c in ('USD', 'JPY', 'GBP', 'CHF', 'CNY')), (D[0], len(D))
# Guards against a broken file: stop on a gap, a currency that goes missing, a rate that vanishes, or a jump no quoted currency has made in years
ENDED = {'BGN', 'CYP', 'EEK', 'HRK', 'LTL', 'LVL', 'MTL', 'ROL', 'RUB', 'SIT', 'SKK', 'TRL'}   # add a currency here when the ECB stops quoting it
day = datetime.date.fromisoformat
assert all((day(b) - day(a)).days <= 6 for a, b in zip(D, D[1:])), 'gap between days'
published = ROOT / 'data' / 'daily.csv'
old = {r['date']: r for r in csv.DictReader(open(published))} if published.exists() else {}
seen = {}
for d in D:
    for c, x in zip(cur, days[d]):
        assert x or not old.get(d, {}).get(c), ('rate vanished', d, c)
        assert x or c in ENDED or d in old, ('no rate', d, c)
        if x and c in seen and d not in old and old: assert 1 / 1.5 < float(x) / seen[c] < 1.5, ('jump', d, c, seen[c], x)
        if x: seen[c] = float(x)
with open(published, 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['date', *cur]); w.writerows([d, *days[d]] for d in D)
with open(ROOT / 'data' / 'currencies.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['code', 'currency', 'first_date', 'last_date', 'last_rate', 'lowest_rate', 'lowest_date', 'highest_rate', 'highest_date', 'change_in_euro_value_over_year_pct'])
    for i, c in enumerate(cur):
        s = [(d, days[d][i]) for d in D if days[d][i]]; lo, hi = min(s, key=lambda x: float(x[1])), max(s, key=lambda x: float(x[1])); last = s[-1]
        ago = str(int(last[0][:4]) - 1) + last[0][4:]; prev = [x for x in s if x[0] <= ago]
        ch = round((float(last[1]) / float(prev[-1][1]) - 1) * 100, 1) if prev and last[0] == D[-1] else ''
        w.writerow([c, NAMES[c], s[0][0], last[0], last[1], lo[1], lo[0], hi[1], hi[0], ch])
print('daily', len(D), D[0], D[-1], len(cur), 'currencies')
