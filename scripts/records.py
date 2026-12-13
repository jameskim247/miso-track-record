"""Deterministic public Core tables. All cash arithmetic uses decimal dollars."""
import csv
import datetime as dt
import hashlib
import io
import json
from decimal import Decimal as D
from itertools import groupby
from pathlib import Path
from statistics import stdev

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / 'data/core'
PROOF = ROOT / 'proof/core'
BEGIN, END, FIRST = '2021-01-01', '2026-12-03', '2026-12-14'
DAY = dt.timedelta(days=1)
date = dt.date.fromisoformat
DAILY = 'date signal_date status pnl gross_pnl cumulative_pnl pnl_drawdown placed_mw awarded_mw fill_rate settlement_proof_id proof_id'.split()
COUNT = 'status calendar_days settled_days pending_days missing_days unverified_days out_of_record_days placed_mw awarded_mw fill_rate'
PERIOD = ('period_start period_end ' + COUNT + ' pnl mean_day_pnl worst_day_pnl proof_id').split()
ANNUAL = ('year start_date end_date ' + COUNT + ' total_pnl gross_pnl mean_day_pnl worst_day_pnl annualized_pnl annualized_pnl_mean_to_stdev max_pnl_drawdown latest_settled_date proof_id').split()
CASH = 'date source status placed_mw awarded_mw gross_pnl fees pnl unpriced_orders missing_auction_prices commitment_sha256 evidence_sha256 receipt_sha256 proof_id'.split()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canonical(obj):
    return json.dumps(obj, separators=(',', ':'), sort_keys=True, allow_nan=False).encode()


def signed(headers, row):
    values = {key: str(row.get(key, '')) for key in headers if key != 'proof_id'}
    return dict(values, proof_id=sha(canonical(values)))


def six(x):
    return format(x, '.6f')


def rate(a, p):
    return format(a/p, '.8f') if p else ''


def table(rows, headers):
    f = io.StringIO(newline='')
    w = csv.DictWriter(f, fieldnames=headers, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode()


def points(evidence):
    daily, cash = [], []
    running = peak = D(0)
    for receipt in evidence:
        day = receipt['date']
        row = dict(date=day, signal_date=(date(day)-DAY).isoformat(),
                   placed_mw=receipt.get('placed_mw', ''), status=receipt['status'])
        if row['status'] == 'settled':
            running += D(receipt['pnl'])
            peak = max(peak, running)
            row.update(pnl=receipt['pnl'], gross_pnl=receipt['gross_pnl'],
                       cumulative_pnl=six(running), pnl_drawdown=six(running-peak),
                       awarded_mw=receipt['awarded_mw'],
                       fill_rate=rate(D(receipt['awarded_mw']), D(receipt['placed_mw'])),
                       settlement_proof_id=receipt['receipt_sha256'])
        daily.append(signed(DAILY, row))
        cash.append(signed(CASH, receipt))
    return daily, cash


def summary(rows):
    priced = [r for r in rows if r['status']=='settled']
    values = [D(x['pnl']) for x in priced]
    if not values:
        return {}
    total, high, loss = D(0), D(0), D(0)
    for v in values:
        total += v
        high = max(total, high)
        loss = min(loss, total-high)
    n = len(values)
    sd = stdev(values) if n>1 else 0
    p, a, g = [sum(D(x[k]) for x in priced) for k in ('placed_mw', 'awarded_mw', 'gross_pnl')]
    return dict(total_pnl=six(total), gross_pnl=six(g), placed_mw=six(p), awarded_mw=six(a),
                fill_rate=rate(a, p), mean_day_pnl=six(total/n), worst_day_pnl=six(min(values)),
                annualized_pnl=six(total*365/n), max_pnl_drawdown=six(loss),
                annualized_pnl_mean_to_stdev=six(total/n/sd*D(365).sqrt()) if sd else '',
                latest_settled_date=priced[-1]['date'])


def groups(rows, freq):
    def bucket(r):
        t = date(r['date'])
        if freq=='week':
            return t - t.weekday()*DAY
        return t.replace(day=1, month=1 if freq=='year' else t.month)
    for start, subset in groupby(rows, bucket):
        sub = list(subset)
        if freq=='week':
            end = start+6*DAY
        elif freq=='month':
            end = (start+32*DAY).replace(day=1)-DAY
        else:
            end = start.replace(month=12, day=31)
        left, right = max(start, date(BEGIN)), min(end, date(rows[-1]['date']))
        fields = summary(sub)
        counts = [r['status'] for r in sub]
        days = (right-left).days+1
        done = counts.count('settled')
        fields.update(status='settled' if done==days else 'partial' if done else 'pending',
                      calendar_days=days, settled_days=done,
                      pending_days=counts.count('pending_settlement'),
                      missing_days=counts.count('missing_decision'),
                      unverified_days=counts.count('unverified_decision'),
                      out_of_record_days=days-len(sub))
        if freq=='year':
            yield signed(ANNUAL, dict(fields, year=start.year, start_date=left, end_date=right))
        else:
            yield signed(PERIOD, dict(fields, period_start=left, period_end=right, pnl=fields.get('total_pnl','')))


def output(evidence):
    daily, cash = points(evidence)
    years = list(groups(daily, 'year'))
    replay = [x for x in daily if x['date']<=END]
    hist = summary(replay)
    require(len(replay)==2163 and hist['total_pnl']=='11788606.440000' and
            hist['max_pnl_drawdown']=='-448449.708000' and hist['gross_pnl']=='14261660.088000'
            and hist['awarded_mw']=='19023489.600000', 'Historical control totals')
    meta = dict(portfolio='Core', currency='USD', sizing_basis='Matched legs use 6 or 12 MW. Standalone demand is limited to 12 MW per location-hour before modeled clearing.', market_impact=False,
                fee_per_awarded_mwh='0.13', last_record=daily[-1]['date'],
                historical=dict(first=BEGIN, last=END, priced_days=2161, unpriced_days=['2023-06-01','2023-06-02'],
                    pre_march_2024='Conditional on incomplete input timestamps or node connectivity. Of 1,155 decisions, 828 use undated lagged price files.',
                    missing_prices='Missing auction prices are modeled as no award. A crossed order lacking a settlement price excludes the entire day.',
                    evidence='Retrospective aggregate receipts for the replacement series. The predecessor commitment for December 13 is excluded. No historical pre-bid timestamp claims.', results=hist),
                outside_record=dict(first='2026-12-04', last='2026-12-13'),
                forward=dict(first_scheduled_operating_day=FIRST, days=len(daily)-len(replay),
                             priced_days=sum(x['date']>=FIRST and x['status']=='settled' for x in daily),
                             results=summary([x for x in daily if x['date']>=FIRST]),
                             decision_window='10:00 inclusive to 10:30 exclusive Eastern time on the preceding date.'),
                calculation='Sums use priced dates only. A day with unresolved crossings has no partial cash in performance. Drawdowns start at zero per reporting window. Weekly periods start Monday.',
                units='Hourly leg MW summed across both sides and hours, numerically MWh. Fill rate is total awarded divided by submitted quantity on priced days.',
                integrity='proof_id hashes compact sorted UTF-8 JSON of all other CSV fields as strings. settlement_proof_id hashes the exact aggregate receipt bytes. Evidence digests bind private records. No independent validation of orders or fills is implied.')
    files = {'daily.csv':table(daily,DAILY), 'reconciliation.csv':table(cash,CASH),
             'weekly.csv':table(groups(daily,'week'),PERIOD), 'monthly.csv':table(groups(daily,'month'),PERIOD),
             'summary.csv':table(years,ANNUAL), 'publication.json':(json.dumps(meta, indent=2, sort_keys=True)+'\n').encode()}
    return {CORE/name:data for name,data in files.items()}, daily, years
