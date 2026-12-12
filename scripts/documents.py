"""Compare the fixed investor snapshot and generate the current README from Core."""
import csv
import re
from records import ROOT, BEGIN, END, FIRST, D, date, require, sha, summary, table, DAILY

HISTORY = 'f32f8e4cbe51828536aa323f1d41bf870f811b7076fe3755e359d9304ec12a83'
DOCUMENTS = {
    'currentiq-miso-investor-brief.pdf': '0d05b584c6f6742e3cc0f49c38265915577d288077d46b1828df9d640372d356',
    'miso-investor-overview.md': '9b7b20177fdaf113e31fe9d7ae6734c19f571738d151f680724cb68280f38ed7',
    'fees.md': 'd826b97d2434fbdf8d2929e76c13d51445b51c35bed0a4fa5321afb1b34e92e1',
    'submission-credit.md': '41fff855e4e8aff62e5f12fbf7821e81b0d0558e081974dbf62400ab4fc975f4',
    'assets/miso-historical-performance-data.csv': 'a86a45ae19f7c5bd7d7eb8627449fe053fdc8b44fa252a753503a9aa871057a9',
    'assets/miso-historical-performance.png': '5a116f487b0196d830387ccb3cfd831c18e784422d25151aeef602e0f93ecc0a',
}


def money(number):
    x = D(number)
    return ('−' if x<0 else '') + f'${abs(x):,.0f}'


def long(day):
    t = date(day)
    return f'{t:%B} {t.day}, {t.year}'


def readme(rows, years):
    priced = [r for r in rows if r['status']=='settled']
    total = summary(priced)
    common = [r for r in priced if '2024-01-01'<=r['date']<='2026-11-30']
    ratio = lambda sample: format(D(summary(sample)['annualized_pnl_mean_to_stdev']),'.3f')
    annual = []
    for y in years:
        if not y['total_pnl']:
            continue
        label = y['year']
        t = date(y['latest_settled_date'])
        if (t.month,t.day)!=(12,31):
            label += f' through {t:%B} {t.day}'
        annual.append(f"| {label} | {money(y['total_pnl'])} |")
    annual.append(f"| **Total** | **{money(total['total_pnl'])}** |")
    lines = '\n'.join(annual)
    fwd = [r for r in rows if r['date']>=FIRST]
    if fwd:
        fp = [r for r in fwd if r['status']=='settled']
        pending = sum(x['status']=='pending_settlement' for x in fwd)
        other = len(fwd)-len(fp)-pending
        p = money(summary(fp)['total_pnl']) if fp else 'awaiting first settlement'
        schedule = (f"Forward paper decisions through {long(fwd[-1]['date'])} cover {len(fp):,} settled, "
                    f"{pending:,} pending and {other:,} missing or unverified days. "
                    f"Forward modeled net P&L is {p}." if fp else
                    f"Forward paper decisions through {long(fwd[-1]['date'])} cover {pending:,} pending and "
                    f"{other:,} missing or unverified days. No forward P&L has settled.")
    else:
        schedule = 'The first forward operating day is scheduled for December 13, 2026.'
    return f"""# CurrentIQ | MISO Virtual Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for Midcontinent Independent System Operator (MISO) virtual trading. We are seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-miso-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/miso-investor-overview.md)**

## Latest published paper results

{long(BEGIN)}–{long(total['latest_settled_date'])} · {len(priced):,} priced days · 6× modeled quantities

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Core** | **{money(total['total_pnl'])}** | **{money(-D(total['max_pnl_drawdown']))}** |

**Basis.** Hypothetical paper results at six times the original research quantities, assuming unchanged market prices and proportional awards. Modeled P&L deducts $0.13 per awarded MWh. The baseline excludes market impact, financing and additional participant-specific settlement charges. Execution capacity at this size remains unverified.

### Annualized daily P&L Sharpe

**{ratio(common)}** for the common comparison window **January 1, 2024–November 30, 2026** ({len(common):,} daily observations). **{ratio(priced)}** across all priced days.

The ratio uses mean daily net dollar P&L divided by its sample standard deviation, multiplied by √365, with a zero benchmark.

### Annual results

| Period | Modeled net P&L |
|---|---:|
{lines}

Totals use unrounded daily amounts. The historical replay ends December 3, 2026. Input coverage is incomplete before March 2024. June 1–2, 2023 remain unpriced. December 4–12, 2026 fall outside the record. {schedule}

## Data and verification

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Reconciliation](data/core/reconciliation.csv) · [Coverage](data/core/publication.json)

[Risk and stress tests](data/risk/stress.md) · [Fees](data/docs/fees.md) · [Submission and credit](data/docs/submission-credit.md) · [File hashes](proof/records.sha256)

Run `python3 scripts/verify.py` from the repository root to verify the calendar, aggregate receipts, calculations, document bindings and file integrity. Forward timestamps require OpenSSL and a current CA bundle. Historical hashes establish consistency of the published aggregates. Only signed forward commitments establish when a decision digest existed. The order details remain private.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits. An execution and capital assessment can then define a constrained forward evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
""".encode()


def verify(rows):
    history = [r for r in rows if r['date']<=END]
    require(sha(table(history, DAILY))==HISTORY, 'Historical ledger changed')
    doc = ROOT/'data/docs'
    for name, expected in DOCUMENTS.items():
        require(sha((doc/name).read_bytes())==expected, 'Investor snapshot changed '+name)
    with (doc/'assets/miso-historical-performance-data.csv').open(encoding='utf-8', newline='') as f:
        chart = list(csv.DictReader(f))
    require(len(chart)==len(history), 'Chart length')
    for a,b in zip(chart,history):
        require(a['date']==b['date'], 'Chart date')
        for key in ('pnl','cumulative_pnl','pnl_drawdown'):
            require((not a[key] and not b[key]) or D(a[key])==D(b[key]), 'Chart data')
    for path in [ROOT/'README.md', ROOT/'data/risk/stress.md', *doc.glob('*.md')]:
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if target.startswith(('https://','mailto:','#')):
                continue
            link = (path.parent/target.split('#')[0]).resolve()
            require(link.is_relative_to(ROOT) and link.is_file(), 'Broken link '+target)
