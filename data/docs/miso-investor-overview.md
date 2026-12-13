# CurrentIQ | MISO Virtual Trading

## A capital and execution partnership for systematic virtual trading

**Agreement + cap · Historical research through December 3, 2026 · 2× modeled quantities**

CurrentIQ seeks a partner with qualified access to the Midcontinent Independent System Operator (MISO) market, execution capability, collateral and an agreed risk mandate. CurrentIQ would provide proprietary research, proposed daily portfolios and reconciliation support.

The Agreement + cap simulation earned **$11,788,606 after modeled transaction fees** across 2,161 priced days. The largest daily-close drawdown was **$448,450**. That result depends on proportional awards and unchanged market prices at twice the capped Agreement quantities. **Execution capacity remains unverified.** No actual orders, account returns or pre-deadline decisions are represented in this historical snapshot.

The most consequential question for a partner is how much margin survives execution. The simulation retained **$0.620 per awarded MWh** after its fee allowance. Another $0.25 per awarded MWh leaves $7.03 million. Another $0.50 leaves $2.28 million.

[Investor brief (PDF)](currentiq-miso-investor-brief.pdf) · [Daily ledger](../core/daily.csv) · [Fees](fees.md) · [Submission and credit](submission-credit.md) · [Risk and stress tests](../risk/stress.md)

**Forward coverage.** The historical simulation ends December 3, 2026. This portfolio replaces an earlier series. December 4–13 lie outside its record, including a December 13 decision that belonged to the retired portfolio. The first scheduled operating day for the new strategy is December 14, 2026. This dated snapshot excludes all forward results.

## Published results

![Agreement + cap hypothetical cumulative net P&L and daily drawdown at 2× quantities, January 2021 through December 3, 2026. The deepest drawdown occurred in September 2021.](assets/miso-historical-performance.png)

[Chart data](assets/miso-historical-performance-data.csv) · [Weekly](../core/weekly.csv) · [Monthly](../core/monthly.csv) · [Annual](../core/summary.csv) · [Reconciliation](../core/reconciliation.csv)

| Period | Priced days | Gross P&L | Modeled fees | Modeled net P&L | Sharpe | Max drawdown |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2021 | 365 | $2,529,886 | $447,683 | $2,082,202 | 2.86 | −$448,450 |
| 2022 | 365 | $3,146,947 | $403,225 | $2,743,722 | 6.47 | −$179,125 |
| 2023 | 363 | $2,092,769 | $394,207 | $1,698,562 | 4.17 | −$206,638 |
| 2024 | 366 | $2,078,941 | $430,254 | $1,648,688 | 4.44 | −$146,692 |
| 2025 | 365 | $1,684,532 | $380,998 | $1,303,534 | 3.21 | −$206,394 |
| 2026 through 3 Dec | 337 | $2,728,585 | $416,687 | $2,311,898 | 7.34 | −$133,102 |
| **Full period** | **2,161** | **$14,261,660** | **$2,473,054** | **$11,788,606** | **4.27** | **−$448,450** |

Annual drawdowns start at zero each January. The full series carries its high-water mark across years. Dollar amounts round independently from unrounded observations, so displayed totals can differ slightly from the sum of the annual figures. December 2026 includes three days.

### Comparing like periods

| Operating dates | Priced days | Modeled net P&L | Annualized daily P&L Sharpe | Max drawdown |
| --- | ---: | ---: | ---: | ---: |
| January 1, 2021 to December 3, 2026 | 2,161 | $11,788,606 | 4.267 | −$448,450 |
| January 1, 2024 to November 30, 2026 | 1,065 | $5,248,299 | 4.788 | −$206,394 |
| March 1, 2024 to December 3, 2026 | 1,008 | $4,976,543 | 4.910 | −$206,394 |

The second row is the common comparison window across CurrentIQ publications. The third starts when historical disconnected-node reports were available for the pre-bid screen. The common window includes 60 days before that coverage began.

Daily P&L Sharpe equals the mean of priced daily net dollars divided by their sample standard deviation and multiplied by √365, with a zero benchmark. Multiplying every amount by two leaves this ratio unchanged. Serial dependence, concentrated gains and historical model selection can weaken its predictive value.

### Losses and concentration

- **61 of 70 complete months** and **1,417 of 2,161 priced days** were profitable. The monthly count excludes June 2023 and December 2026. September 2021 was the worst complete month at −$243,027.
- **The five best days earned $882,235**, or 7.5% of total net P&L. Removing them leaves $10,906,371. This is a concentration test using hindsight.
- **August 16 to September 19, 2021** included the largest daily loss of $238,552 on September 16. The portfolio recovered its August 15 peak on November 12.
- **Winter Storm Elliott, December 21 to 26, 2022**, earned $253,401 with a $32,540 drawdown within the event.
- **June 21 to 24, 2025** lost $206,394. The previous peak was recovered on August 14.

## What the simulation measures

Virtual supply sells day-ahead and buys back in real time. Virtual demand buys day-ahead and sells back in real time. These financial positions expose the portfolio to price differences at each location. An award on only one side of an intended offset can leave directional exposure. [MISO virtual trading guide, pages 9 and 12](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=9)

The model applies a 6 MW cap to standalone demand per location-hour, then doubles all order quantities. The resulting matched legs are 6 or 12 MW and standalone orders are at most 12 MW. Locations, direction, prices and proportions stay fixed. It models full awards on strict auction-price crossings at eligible locations and a single-block settlement adjustment. The historical prices do not respond to the proposed orders. MISO includes virtual orders in its auction and can partially clear marginal blocks. A larger submission may therefore change the award and the price. [Clearing and settlement assumptions](fees.md) · [MISO guide, pages 11–12](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=11)

| Gross activity on priced days | Modeled amount |
| --- | ---: |
| Aggregate submitted volume | 266,981,769.6 MWh |
| Aggregate awarded volume | 19,023,489.6 MWh |
| Awarded / submitted | 7.13% |
| Peak gross hourly submission | 11,928 MW |
| Peak gross daily submission | 288,000 MWh |

The fill rate is volume weighted. Most submitted volume fails the modeled price or eligibility tests. A low average fill rate does little to constrain exposure in a particular hour when many orders clear together. [Execution by day](../risk/execution_daily.csv)

### How reliable is the historical evidence?

This is a retrospective reconstruction. Researchers used these years when developing and comparing portfolios. File hashes establish consistency of published results only. They cannot establish an independent holdout, contemporaneous submission, market acceptance or settlement by MISO.

- The first 1,155 decisions lack the earlier disconnected-node reports needed for the pre-bid screen. The reconstruction assumes delivery connectivity before February 27, 2024. Of those 1,155 decisions, 828 depend on some archived price files whose publication timing could not be established. A published price alone cannot demonstrate that a transaction could clear. [MISO disconnected-node guidance](https://help.misoenergy.org/knowledgebase/article/KA-01026/en-us)
- On 23 priced days, 2,689 orders lacked an auction price and received zero modeled awards. Excluding those 23 days leaves 2,138 priced days, $11,621,316 in net P&L, Sharpe 4.267 and a $479,078 maximum drawdown.
- On June 1 and June 2, 2023, each day had 11 crossings with incomplete settlement prices. Both dates remain in the calendar. Performance excludes their entire daily results, including partial cash. The next priced day resumes from the prior priced close. Missing outcomes could change the reported drawdown.

## Economics and capital to assess

At fixed awards, the $0.13 per MWh fee allowance totals $2,473,054. It is a research assumption. Financing, actual market impact and additional participant-specific charges remain outside the baseline. A participant should price those items and test which awards would change. [Fee reconciliation and sensitivities](fees.md)

Using a hypothetical 288,000 MWh daily limit, a $12/MWh marginal price differential and two days gives **$6,912,000 in estimated virtual exposure**. A partner also needs room for other account commitments and settlement obligations. The historical $448,450 drawdown measures trading losses, a separate question from credit allocation or cash needs. [Credit calculation and liquidity scenarios](submission-credit.md)

## A proposed partner review

1. **Reconcile the historical record.** Select routine and adverse days. Review data availability, price crossings, submitted quantities, fee schedules and deviations from the partner's settlement statements.
2. **Assess execution and capital.** Map the proposed portfolio to account and volume limits. Test partial awards, a rejected submission, changed auction prices, delayed receipts and correlated losses. Set limits and escalation procedures before any capital decision.
3. **Evaluate a fixed forward specification.** Agree on size, cutoff, benchmark and risk limits before observing outcomes. Independently timestamp proposed orders, preserve acknowledgments where available and reconcile every revision. Keep historical reconstruction and prospective evidence distinct.

CurrentIQ would retain its existing research and software. The partner would control market access, collateral, execution and risk approval. Both parties would agree on commercial terms and a separate decision to commit capital.

**James Kim, PhD · CurrentIQ LLC** · [james@currentiq.app](mailto:james@currentiq.app) · [currentiq.app](https://currentiq.app)

[Repository and verification instructions](../../README.md) · [Published coverage](../core/publication.json) · [File checksums](../../proof/records.sha256)
