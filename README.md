# CurrentIQ | MISO Virtual Trading

Jan 1, 2023 to Dec 16, 2026 · 1,446 daily observations  
Simulated P&L in USD after modeled costs.

[Investor brief (PDF)](data/docs/currentiq-miso-investor-brief.pdf) · [Investor overview](data/docs/miso-investor-overview.md)

| Cumulative P&L | Annualized Sharpe | Maximum drawdown | Worst day |
|---:|---:|---:|---:|
| **$7,016,906** | **4.631** | **-$206,638** | **-$119,945** |

![Cumulative P&L and drawdown](data/docs/assets/performance.svg)

## Annual results

| Year | P&L | Maximum drawdown | Worst day | Required capital | ROC |
|---|---:|---:|---:|---:|---:|
| 2023 | $1,705,267 | -$206,638 | -$110,196 | Pending | Pending |
| 2024 | $1,648,688 | -$146,692 | -$71,155 | Pending | Pending |
| 2025 | $1,303,534 | -$206,394 | -$119,945 | Pending | Pending |
| 2026 | $2,359,417 | -$133,102 | -$78,968 | Pending | Pending |

## Coverage

Blank amounts are pending and excluded from totals. A zero is a reported result. Each period shows reported days and calendar days within the dates shown. Partial periods include only reported days.

Required capital covers operating needs plus twice maximum drawdown. ROC includes 4% annual interest on available cash. Trading P&L excludes interest.

Simulated fills exclude own-price impact. Executable depth remains unverified. Modeled costs are estimates. Settlement charges remain under review.

## Risk

Market prices, liquidity and execution costs can change results. Losses can exceed the drawdown shown.

Partial totals use reported days only. Blanks are pending. Estimates may be revised. Sharpe uses daily P&L and sample volatility, annualized by √365. Annual drawdowns reset each January.

## Data

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv)
