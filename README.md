# CurrentIQ · MISO Virtual Trading

MISO virtual bids trade location-specific differences between day-ahead and real-time prices.

**Simulated results · March 3, 2023 – December 28, 2026 · 1,397 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.27M | 3.04 | 77.6% | -19.5% | -$126K | 38 / 46 |
| **[Long + Short](data/portfolios/long-short/daily.csv)** | $2.01M | 3.48 | 75.6% | -17.4% | -$166K | 39 / 46 |
| [Balanced](data/strategies/balanced/daily.csv) | $1.78M | 3.54 | 74.5% | -19.5% | -$189K | 38 / 46 |
| [Long](data/strategies/long/daily.csv) | $916K | 3.11 | 58.2% | -18.2% | -$94K | 35 / 46 |
| [Balanced + Short](data/portfolios/balanced-short/daily.csv) | $2.71M | 3.34 | 72.0% | -19.8% | -$259K | 40 / 46 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows led the ranking at the original selection date.

![Cumulative simulated trading P&L and drawdown for Short and Long + Short](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Dec 28 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Short | $1,034,516 | $1,452,622 | $901,225 | $1,477,342 | $4,865,705 |
| Long + Short | $1,953,247 | $2,314,693 | $1,220,715 | $2,196,309 | $7,684,965 |
| Balanced | $2,238,836 | $1,964,534 | $1,075,518 | $1,549,334 | $6,828,222 |
| Long | $1,129,118 | $1,154,273 | $417,603 | $803,723 | $3,504,718 |
| Balanced + Short | $2,906,703 | $2,936,264 | $1,752,329 | $2,793,937 | $10,389,233 |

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
