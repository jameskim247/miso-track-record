# CurrentIQ · MISO Virtual Trading

MISO virtual bids trade location-specific differences between day-ahead and real-time prices.

**Simulated results · March 3, 2023 – December 26, 2026 · 1,395 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

Recent results include estimates. [Dates and basis](methodology.md#recent-results)

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.27M | 3.04 | 77.7% | -19.5% | -$126K | 38 / 46 |
| **[Long + Short](data/portfolios/long-short/daily.csv)** | $2.01M | 3.48 | 75.4% | -17.4% | -$166K | 39 / 46 |
| [Balanced](data/strategies/balanced/daily.csv) | $1.79M | 3.54 | 74.6% | -19.5% | -$189K | 38 / 46 |
| [Long](data/strategies/long/daily.csv) | $916K | 3.11 | 58.1% | -18.3% | -$94K | 35 / 46 |
| [Balanced + Short](data/portfolios/balanced-short/daily.csv) | $2.71M | 3.34 | 72.0% | -19.8% | -$259K | 40 / 46 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows led the ranking at the original selection date.

![Cumulative simulated trading P&L and drawdown for Short and Long + Short](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Dec 26 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Short | $1,033,853 | $1,451,137 | $901,337 | $1,477,813 | $4,864,140 |
| Long + Short | $1,944,672 | $2,312,616 | $1,217,694 | $2,193,324 | $7,668,305 |
| Balanced | $2,237,835 | $1,965,441 | $1,075,612 | $1,551,279 | $6,830,167 |
| Long | $1,129,211 | $1,152,810 | $418,086 | $801,732 | $3,501,839 |
| Balanced + Short | $2,895,806 | $2,933,017 | $1,750,759 | $2,791,744 | $10,371,327 |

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

[Daily commitments](commitments.csv) link simulated results to decisions recorded before the bidding cutoff. [How to verify](data/README.md#decision-verification)
