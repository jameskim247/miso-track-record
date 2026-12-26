# CurrentIQ · MISO Virtual Trading

MISO virtual bids trade location-specific differences between day-ahead and real-time prices.

**Simulated results · March 3, 2023 – November 30, 2026 · 1,369 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.28M | 3.04 | 78.4% | -19.5% | -$126K | 37 / 45 |
| **[Long + Short](data/portfolios/long-short/daily.csv)** | $2.04M | 3.51 | 76.8% | -17.4% | -$166K | 38 / 45 |
| [Balanced](data/strategies/balanced/daily.csv) | $1.81M | 3.56 | 75.5% | -19.5% | -$189K | 37 / 45 |
| [Long](data/strategies/long/daily.csv) | $942K | 3.17 | 59.7% | -18.3% | -$94K | 35 / 45 |
| [Balanced + Short](data/portfolios/balanced-short/daily.csv) | $2.75M | 3.35 | 72.8% | -19.8% | -$259K | 39 / 45 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows lead the full-period ranking.

![Cumulative simulated trading P&L and drawdown for Short and Long + Short](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Nov 30 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Short | $1,033,853 | $1,451,137 | $901,337 | $1,430,965 | $4,817,292 |
| Long + Short | $1,944,672 | $2,312,616 | $1,217,694 | $2,182,409 | $7,657,390 |
| Balanced | $2,237,835 | $1,965,441 | $1,075,612 | $1,506,657 | $6,785,546 |
| Long | $1,129,211 | $1,152,810 | $418,086 | $831,414 | $3,531,521 |
| Balanced + Short | $2,895,806 | $2,933,017 | $1,750,759 | $2,717,955 | $10,297,538 |

Dollar results cover only the dates shown. Individual years are not annualized. The simulation starts March 3, 2023. Participant-specific real-time revenue sufficiency guarantee (RSG) charges are uncertain, especially for March 2023.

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
