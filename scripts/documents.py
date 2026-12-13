"""Compare the fixed investor snapshot and generate the current README from Agreement + cap."""
import csv
import re
from records import ROOT, BEGIN, END, FIRST, D, date, require, sha, summary, table, DAILY

HISTORY = '616e4ace7a6bb74e6bf6b29bad0e3a43d8d48513f58e597615c077453faa61a1'
DOCUMENTS = {
    'currentiq-miso-investor-brief.pdf': 'dccd3533a8bac99fe138b01184ff3576bf029d29ce425cc88cd5d7216c29f528',
    'miso-investor-overview.md': 'a09af1f1cb19c3ebd838ae1fe70211e0a424cfba826c8e0ab905f1131a2345ed',
    'fees.md': 'bf8dea4a0868316318ee9e01726c0f38764e8572d416e334d1fddfa8ed347d6d',
    'submission-credit.md': '9e5e117d7eff7b5233acecf3adc0d0f75a95998d80af8a3442723927792f4d97',
    'assets/miso-historical-performance-data.csv': '1509b05fd9edd925ceba95ec4bdb68db346876e300999bf86172d4a4be30b981',
    'assets/miso-historical-performance.png': 'd251a53a313b00b9bc82d5958291fbde5acf2ac748d281412c351e1813aef57d',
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
        schedule = 'The first forward operating day is scheduled for December 14, 2026.'
    return f"""# CurrentIQ | MISO Virtual Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for Midcontinent Independent System Operator (MISO) virtual trading. We are seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-miso-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/miso-investor-overview.md)**

## Latest published paper results

{long(BEGIN)}–{long(total['latest_settled_date'])} · {len(priced):,} priced days · 2× capped Agreement quantities

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Agreement + cap** | **{money(total['total_pnl'])}** | **{money(-D(total['max_pnl_drawdown']))}** |

**Basis.** Hypothetical paper results at twice the capped Agreement quantities, assuming unchanged market prices and proportional awards. Modeled P&L deducts $0.13 per awarded MWh. The baseline excludes market impact, financing and additional participant-specific settlement charges. Execution capacity at this size remains unverified.

### Annualized daily P&L Sharpe

**{ratio(common)}** for the common comparison window **January 1, 2024–November 30, 2026** ({len(common):,} daily observations). **{ratio(priced)}** across all priced days.

The ratio uses mean daily net dollar P&L divided by its sample standard deviation, multiplied by √365, with a zero benchmark.

### Annual results

| Period | Modeled net P&L |
|---|---:|
{lines}

Totals use unrounded daily amounts. This release replaces the earlier portfolio. Its December 13 commitment belongs to the retired series and remains in Git history. The historical replay ends December 3, 2026. Input coverage is incomplete before March 2024. June 1–2, 2023 remain unpriced. December 4–13, 2026 fall outside the record. {schedule}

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
