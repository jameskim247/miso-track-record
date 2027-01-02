# CurrentIQ · MISO Virtual Trading

MISO virtual bids trade location-specific differences between day-ahead and real-time prices.

**Simulated results · March 3, 2023 – January 1, 2027 · 1,401 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.26M | 3.02 | 77.2% | -19.5% | -$126K | 38 / 47 |
| **[Long + Short](data/portfolios/long-short/daily.csv)** | $2.00M | 3.47 | 75.3% | -17.4% | -$166K | 38 / 47 |
| [Balanced](data/strategies/balanced/daily.csv) | $1.78M | 3.54 | 74.3% | -19.5% | -$189K | 38 / 47 |
| [Long](data/strategies/long/daily.csv) | $914K | 3.11 | 58.1% | -18.2% | -$94K | 35 / 47 |
| [Balanced + Short](data/portfolios/balanced-short/daily.csv) | $2.71M | 3.34 | 71.8% | -19.8% | -$259K | 40 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows led the ranking at the original selection date.

![Cumulative simulated trading P&L and drawdown for Short and Long + Short](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 | 2027 to Jan 01 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Short | $1,033,858 | $1,452,644 | $906,244 | $1,462,244 | $0 | $4,854,990 |
| Long + Short | $1,950,621 | $2,319,419 | $1,224,004 | $2,185,028 | $0 | $7,679,072 |
| Balanced | $2,238,384 | $1,966,070 | $1,080,385 | $1,555,561 | $0 | $6,840,400 |
| Long | $1,129,528 | $1,156,558 | $418,360 | $804,151 | $0 | $3,508,597 |
| Balanced + Short | $2,903,643 | $2,939,821 | $1,761,493 | $2,785,350 | $0 | $10,390,307 |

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
