# CurrentIQ · MISO Virtual Trading

MISO virtual bids trade location-specific differences between day-ahead and real-time prices.

**Simulated results · March 3, 2023 – December 27, 2026 · 1,396 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.27M | 3.04 | 77.7% | -19.5% | -$126K | 38 / 46 |
| **[Long + Short](data/portfolios/long-short/daily.csv)** | $2.01M | 3.49 | 75.7% | -17.4% | -$166K | 39 / 46 |
| [Balanced](data/strategies/balanced/daily.csv) | $1.79M | 3.54 | 74.6% | -19.5% | -$189K | 38 / 46 |
| [Long](data/strategies/long/daily.csv) | $917K | 3.11 | 58.3% | -18.2% | -$94K | 35 / 46 |
| [Balanced + Short](data/portfolios/balanced-short/daily.csv) | $2.72M | 3.35 | 72.1% | -19.8% | -$259K | 40 / 46 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows led the ranking at the original selection date.

![Cumulative simulated trading P&L and drawdown for Short and Long + Short](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Dec 27 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Short | $1,034,516 | $1,452,622 | $901,225 | $1,479,539 | $4,867,903 |
| Long + Short | $1,953,247 | $2,314,693 | $1,220,715 | $2,199,529 | $7,688,184 |
| Balanced | $2,238,836 | $1,964,534 | $1,075,518 | $1,556,286 | $6,835,174 |
| Long | $1,129,118 | $1,154,273 | $417,603 | $804,730 | $3,505,724 |
| Balanced + Short | $2,906,703 | $2,936,264 | $1,752,329 | $2,803,620 | $10,398,916 |

Dollar results cover only the dates shown. Individual years are not annualized.

## Daily P&L correlation

| Strategy | Balanced | Long | Short |
| :--- | ---: | ---: | ---: |
| Balanced | — | +0.65 | +0.57 |
| Long | +0.65 | — | +0.32 |
| Short | +0.57 | +0.32 | — |

The portfolios model all component orders in the same auction. They are alternatives to the individual strategies and overlap with them. Low average correlation can coexist with large losses on the same day.

## Hosting a strategy or portfolio

[Contact James Kim, PhD](mailto:info@currentiq.app) to evaluate a complete strategy or portfolio at your desk’s proposed size. A smaller pilot requires its own execution and funding review.

Historical simulations do not establish achievable fills or future returns. [CurrentIQ](https://currentiq.app/)

[Daily IDs](data/decisions.csv) · [How to verify a result](data/README.md#decision-verification)
