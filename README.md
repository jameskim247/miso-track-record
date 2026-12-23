# CurrentIQ | MISO Virtual Trading

Jan 1, 2023 to Dec 22, 2026 · 1,452 daily observations

Simulated P&L in USD. Excludes RSG and constraint charges we could not verify.

[Investor brief (PDF)](data/docs/currentiq-miso-investor-brief.pdf) · [Investor overview](data/docs/miso-investor-overview.md)

| Cumulative P&L | Annualized Sharpe | Maximum drawdown | Worst day |
|---:|---:|---:|---:|
| **$7,428,399** | **4.888** | **-$204,649** | **-$119,660** |

![Cumulative P&L and drawdown](data/docs/assets/performance.svg)

## Annual results

| Year | P&L | Sharpe | Max drawdown | Worst day | Required capital | ROC |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | $1,799,059.02 | 4.405 | -$204,152 | -$109,776 | $7,438,912.44 | 24.89% |
| 2024 | $1,741,056.13 | 4.684 | -$142,611 | -$70,838 | $7,446,183.95 | 23.80% |
| 2025 | $1,387,363.14 | 3.409 | -$204,649 | -$119,660 | $8,436,281.69 | 17.24% |
| 2026 YTD | $2,500,920.27 | 7.651 | -$128,184 | -$78,528 | $7,226,342.70 | 35.35% |

Estimated capital includes operating cash and twice the maximum drawdown. ROC includes 4% annual interest on available cash.

Sharpe uses daily P&L and sample volatility, annualized by √365. Annual drawdowns reset each January.

## Data

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Capital and ROC](data/core/capital.csv) · [Performance](data/core/performance.csv)
