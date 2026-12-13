# CurrentIQ | MISO Virtual Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for Midcontinent Independent System Operator (MISO) virtual trading. We are seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-miso-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/miso-investor-overview.md)**

## Latest published paper results

January 1, 2021–December 3, 2026 · 2,161 priced days

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Core** | **$11,788,606** | **$448,450** |

**Basis.** Core is a hypothetical paper portfolio. The simulation assumes unchanged market prices and proportional awards at the published order sizes. Modeled P&L deducts $0.13 per awarded MWh. The baseline excludes market impact, financing and additional participant-specific settlement charges. Execution capacity at this size remains unverified.

### Annualized daily P&L Sharpe

**4.788** for the common comparison window **January 1, 2024–November 30, 2026** (1,065 daily observations). **4.267** across all priced days.

The ratio uses mean daily net dollar P&L divided by its sample standard deviation, multiplied by √365, with a zero benchmark.

### Annual results

| Period | Modeled net P&L |
|---|---:|
| 2021 | $2,082,202 |
| 2022 | $2,743,722 |
| 2023 | $1,698,562 |
| 2024 | $1,648,688 |
| 2025 | $1,303,534 |
| 2026 through December 3 | $2,311,898 |
| **Total** | **$11,788,606** |

Totals use unrounded daily amounts. This release replaces the earlier portfolio. Its December 13 commitment belongs to the retired series and remains in Git history. The historical replay ends December 3, 2026. Input coverage is incomplete before March 2024. June 1–2, 2023 remain unpriced. December 4–13, 2026 fall outside the record. Forward paper decisions through December 14, 2026 cover 1 pending and 0 missing or unverified days. No forward P&L has settled.

## Data and verification

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Reconciliation](data/core/reconciliation.csv) · [Coverage](data/core/publication.json)

[Risk and stress tests](data/risk/stress.md) · [Fees](data/docs/fees.md) · [Submission and credit](data/docs/submission-credit.md) · [File hashes](proof/records.sha256)

Run `python3 scripts/verify.py` from the repository root to verify the calendar, aggregate receipts, calculations, document bindings and file integrity. Forward timestamps require OpenSSL and a current CA bundle. Historical hashes establish consistency of the published aggregates. Only signed forward commitments establish when a decision digest existed. The order details remain private.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits. An execution and capital assessment can then define a constrained forward evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
