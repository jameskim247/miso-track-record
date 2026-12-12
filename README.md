# CurrentIQ | MISO Virtual Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for Midcontinent Independent System Operator (MISO) virtual trading. We are seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-miso-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/miso-investor-overview.md)**

## Latest published paper results

January 1, 2021–December 3, 2026 · 2,161 priced days · 6× modeled quantities

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Core** | **$9,879,704** | **$524,648** |

**Basis.** Hypothetical paper results at six times the original research quantities, assuming unchanged market prices and proportional awards. Modeled P&L deducts $0.13 per awarded MWh. The baseline excludes market impact, financing and additional participant-specific settlement charges. Execution capacity at this size remains unverified.

### Annualized daily P&L Sharpe

**3.975** for the common comparison window **January 1, 2024–November 30, 2026** (1,065 daily observations). **3.372** across all priced days.

The ratio uses mean daily net dollar P&L divided by its sample standard deviation, multiplied by √365, with a zero benchmark.

### Annual results

| Period | Modeled net P&L |
|---|---:|
| 2021 | $2,039,496 |
| 2022 | $2,527,700 |
| 2023 | $1,043,000 |
| 2024 | $1,173,994 |
| 2025 | $1,068,526 |
| 2026 through December 3 | $2,026,989 |
| **Total** | **$9,879,704** |

Totals use unrounded daily amounts. The historical replay ends December 3, 2026. Input coverage is incomplete before March 2024. June 1–2, 2023 remain unpriced. December 4–12, 2026 fall outside the record. Forward paper decisions through December 13, 2026 cover 1 pending and 0 missing or unverified days. No forward P&L has settled.

## Data and verification

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Reconciliation](data/core/reconciliation.csv) · [Coverage](data/core/publication.json)

[Risk and stress tests](data/risk/stress.md) · [Fees](data/docs/fees.md) · [Submission and credit](data/docs/submission-credit.md) · [File hashes](proof/records.sha256)

Run `python3 scripts/verify.py` from the repository root to verify the calendar, aggregate receipts, calculations, document bindings and file integrity. Forward timestamps require OpenSSL and a current CA bundle. Historical hashes establish consistency of the published aggregates. Only signed forward commitments establish when a decision digest existed. The order details remain private.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits. An execution and capital assessment can then define a constrained forward evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
