# MISO · Methodology

[Results](README.md) · [Investor brief](investor-brief.pdf) · [CSV definitions](data/README.md)

**Simulation · March 3, 2023 – December 27, 2026**. These results replace the previous reporting format. Changes to strategy selection, sizing, clearing and charges make earlier series unsuitable for splicing into this record.

## Market inputs and coverage

A cleared demand bid buys at the day-ahead price and sells at the real-time price. A cleared supply offer sells day-ahead and buys back in real time. The simulation applies these differences to the awarded quantities before subtracting the modeled charges. Strategies may include hedges in the opposite direction.

- **Balanced** — Uses both day-ahead purchases and sales. Partial awards can leave a directional position.
- **Long** — Focuses on buying day-ahead where real-time prices are expected to be higher.
- **Short** — Focuses on selling day-ahead where real-time prices are expected to be lower.

The account recalculates charges on hourly net sales. It aggregates estimated adverse line flows once for the charge allocation and gives no credit for unverified counterflows. The method retains the line estimates from the individual strategies. The simulation starts March 3, 2023. Participant-specific real-time revenue sufficiency guarantee (RSG) charges are uncertain, especially for March 2023. We could not verify every input publication time. The replay retains the original research constraints and precision, uses dated administration, distribution and constraint charges, and estimates demand make-whole costs. Two public reports omit constraint factors for 22 hours. Those allocations are excluded.

**Order handling.** Each account sets price limits and nets opposing orders at the same location and hour before clearing. The [revision register](data/revisions.csv) pairs the [original decisions](https://github.com/jameskim247/miso-track-record/tree/7357dc73e5ebc7536cdc781afcc746f6b3019584/data) with revised execution IDs, including the starting account. Decision IDs identify the source orders. They do not date the revised calculation.

Price impact is the modeled change in clearing price caused by the submitted orders. A portfolio is evaluated as one account, including interacting orders and common charges. Its results cannot be reproduced by adding the component returns. Historical market data cannot establish actual incremental fills, participant-specific credit terms or final invoices.

## Capital and return

For the reference size, operating funding is the greater of a $1M planning floor and peak modeled collateral plus the shortfall from the high-water mark of settled cash before final liquidation. The risk reserve is twice the observed maximum trading drawdown. The floor is a study assumption, not a universal exchange minimum. Funding uses full-history information and may understate future needs.

| Choice | Operating | Reserve | Funding | Adverse P&L / year | Adverse Sharpe | Adverse ROC |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Short | $1,000,000 | $638,922 | $1,638,922 | $636,510 | 1.72 | 37.23% |
| Long + Short | $1,734,365 | $922,241 | $2,656,606 | $887,572 | 1.76 | 27.86% |
| Balanced | $1,463,403 | $932,725 | $2,396,127 | $716,272 | 1.60 | 24.42% |
| Long | $1,000,000 | $573,212 | $1,573,212 | $383,318 | 1.50 | 21.88% |
| Balanced + Short | $2,277,552 | $1,491,986 | $3,769,538 | $944,485 | 1.31 | 20.08% |

Annualized trading ROC equals average daily trading P&L times 365 divided by modeled funding. Calendar returns use each period’s actual P&L over that same fixed denominator. Figures exclude interest, financing, business overhead, taxes, management fees and partner compensation. The adverse sensitivity uses a funding denominator at least as large as the reference case.

A hosted pilot requires a separate replay with the desk’s budget, trade increments, fees and credit terms. Any arrangement to share losses requires separate written terms.

## Selection and risk

The strategies were developed with knowledge of 2023–2026. We evaluated three individual strategies and four combinations. This page shows selected results, including at most two portfolios. The selection favors historical winners. The record provides no independent test of future profitability.

At selection, each calendar segment had to be profitable, as did the full record without its five largest daily gains. Maximum drawdown and worst daily loss could not exceed 20% and 10% of modeled funding. We also checked submission counts and required an adverse Sharpe of at least 1.0 and adverse trading ROC of at least 15%. The adverse scenario models reduced market depth and weaker trading results. It is a sensitivity test, not a loss bound.

The original choices were ordered by the geometric mean of ordinary and adverse Sharpe and trading ROC. Sharpe equals mean daily trading P&L divided by its sample standard deviation times the square root of 365. It includes zero days and does not adjust for serial correlation. Maximum drawdown is the largest decline in cumulative P&L from the preceding high, including a zero opening balance. Correlations use daily P&L on matching dates.

## Record verification

All results are modeled. Estimates and reconstructed orders may be included. [Verify a daily ID](data/README.md#decision-verification).
