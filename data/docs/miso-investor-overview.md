# CurrentIQ | MISO Virtual Trading

## A capital and execution partnership for systematic virtual trading

**Core · Historical research through December 3, 2026 · 6× modeled quantities**

CurrentIQ seeks a partner with qualified access to the Midcontinent Independent System Operator (MISO) market, execution capability, collateral and an agreed risk mandate. CurrentIQ would provide proprietary research, proposed daily portfolios and reconciliation support.

The Core simulation earned **$9,879,704 after modeled transaction fees** across 2,161 priced days. The largest daily-close drawdown was **$524,648**. That result depends on proportional awards and unchanged market prices at six times the research quantities. **Execution capacity remains unverified.** No actual orders, account returns or pre-deadline decisions are represented in this historical snapshot.

The most consequential question for a partner is how much margin survives execution. The simulation retained **$0.416 per awarded MWh** after its fee allowance. Another $0.25 per awarded MWh leaves $3.94 million. Another $0.50 produces a $2.00 million loss.

[Investor brief (PDF)](currentiq-miso-investor-brief.pdf) · [Daily ledger](../core/daily.csv) · [Fees](fees.md) · [Submission and credit](submission-credit.md) · [Risk and stress tests](../risk/stress.md)

**Transition to forward paper trading.** The historical record ends December 3, 2026. December 4 to 12 is a nine-day gap with no forward decisions or performance credited. December 13, 2026 is the first scheduled forward operating day. Check the daily ledger and its evidence for actual coverage. This dated snapshot excludes all forward results.

## Published results

![Core hypothetical cumulative net P&L and daily drawdown at 6× quantities, January 2021 through December 3, 2026. The deepest drawdown occurred in December 2022.](assets/miso-historical-performance.png)

[Chart data](assets/miso-historical-performance-data.csv) · [Weekly](../core/weekly.csv) · [Monthly](../core/monthly.csv) · [Annual](../core/summary.csv) · [Reconciliation](../core/reconciliation.csv)

| Period | Priced days | Gross P&L | Modeled fees | Modeled net P&L | Sharpe | Max drawdown |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2021 | 365 | $2,626,049 | $586,553 | $2,039,496 | 3.24 | −$250,750 |
| 2022 | 365 | $3,058,422 | $530,722 | $2,527,700 | 3.60 | −$524,648 |
| 2023 | 363 | $1,538,507 | $495,508 | $1,043,000 | 2.58 | −$245,572 |
| 2024 | 366 | $1,679,934 | $505,940 | $1,173,994 | 3.81 | −$122,774 |
| 2025 | 365 | $1,569,780 | $501,255 | $1,068,526 | 2.31 | −$213,494 |
| 2026 through 3 Dec | 337 | $2,495,906 | $468,917 | $2,026,989 | 7.20 | −$132,585 |
| **Full period** | **2,161** | **$12,968,599** | **$3,088,895** | **$9,879,704** | **3.37** | **−$524,648** |

Annual drawdowns start at zero each January. The full series carries its high-water mark across years. Dollar amounts round independently from unrounded observations, so the displayed annual net figures sum to $1 more than the total. December 2026 includes three days.

### Comparing like periods

| Operating dates | Priced days | Modeled net P&L | Annualized daily P&L Sharpe | Max drawdown |
| --- | ---: | ---: | ---: | ---: |
| January 1, 2021 to December 3, 2026 | 2,161 | $9,879,704 | 3.372 | −$524,648 |
| January 1, 2024 to November 30, 2026 | 1,065 | $4,267,499 | 3.975 | −$213,494 |
| March 1, 2024 to December 3, 2026 | 1,008 | $4,027,713 | 3.955 | −$213,494 |

The second row is the common comparison window across CurrentIQ publications. The third starts when historical disconnected-node reports were available for the pre-bid screen. The common window includes 60 days before that coverage began.

Daily P&L Sharpe equals the mean of priced daily net dollars divided by their sample standard deviation and multiplied by √365, with a zero benchmark. Multiplying every amount by six leaves this ratio unchanged. Serial dependence, concentrated gains and historical model selection can weaken its predictive value.

### Losses and concentration

- **53 of 70 complete months** and **1,253 of 2,161 priced days** were profitable. The monthly count excludes June 2023 and December 2026. December 2022 was the worst complete month at −$317,882.
- **The five best days earned $979,460**, or 9.9% of total modeled net P&L. Removing them leaves $8,900,245. This is a concentration diagnostic using hindsight.
- **December 4, 2022 lost $338,857**, the largest daily loss. From October 24 through December 12 the portfolio lost $524,648, recovering its previous peak on May 2, 2023.
- **Winter Storm Elliott, December 21 to 26, 2022**, earned $134,590 with an $8,248 drawdown measured within the event. The portfolio was still below its October peak.
- **April 27 to July 11, 2025** lost $213,494. The portfolio recovered the previous peak on August 13. A profitable calendar year can contain months of losses.

## What the simulation measures

Virtual supply sells day-ahead and buys back in real time. Virtual demand buys day-ahead and sells back in real time. These financial positions expose the portfolio to price differences at each location. An award on only one side of an intended offset can leave directional exposure. [MISO virtual trading guide, pages 9 and 12](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=9)

The simulation scales the completed allocations by six. Locations, direction, prices and proportions stay fixed. It models full awards on strict auction-price crossings at eligible locations and a single-block settlement adjustment. The historical prices do not respond to the proposed orders. MISO includes virtual orders in its auction and can partially clear marginal blocks. A larger submission may therefore change the award and the price. [Clearing and settlement assumptions](fees.md) · [MISO guide, pages 11–12](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=11)

| Gross activity on priced days | Modeled amount |
| --- | ---: |
| Aggregate submitted volume | 253,224,893.4 MWh |
| Aggregate awarded volume | 23,760,731.4 MWh |
| Awarded / submitted | 9.38% |
| Peak gross hourly submission | 6,000 MW |
| Peak gross daily submission | 144,000 MWh |

The fill rate is volume weighted. Most submitted volume fails the modeled price or eligibility tests. A low average fill rate does little to constrain exposure in a particular hour when many orders clear together. [Execution by day](../risk/execution_daily.csv)

### How reliable is the historical evidence?

This is a retrospective reconstruction. Researchers used these years when developing and comparing portfolios. File hashes establish consistency of published results only. They cannot establish an independent holdout, contemporaneous submission, market acceptance or settlement by MISO.

- The first 1,155 decisions lack the earlier disconnected-node reports needed for the pre-bid screen. The reconstruction assumes delivery connectivity before February 27, 2024. Of those 1,155 decisions, 828 depend on some archived price files whose publication timing could not be established. A published price alone cannot demonstrate that a transaction could clear. [MISO disconnected-node guidance](https://help.misoenergy.org/knowledgebase/article/KA-01026/en-us)
- On 23 priced days, 2,887 orders lacked an auction price and received zero modeled awards. Excluding those 23 days leaves 2,138 priced days, $9,816,128 in net P&L, Sharpe 3.385 and a $501,325 maximum drawdown.
- June 1 and 2, 2023 have 52 and 57 otherwise eligible crossings without complete settlement prices. Both dates remain in the calendar. Performance excludes their entire daily results, including partial cash. The next priced day resumes from the prior priced close. Missing outcomes could change the reported drawdown.

## Economics and capital to assess

At fixed awards, the $0.13 per MWh fee allowance totals $3,088,895. It is a research assumption. Financing, actual market impact and additional participant-specific charges remain outside the baseline. A participant should price those items and test which awards would change. [Fee reconciliation and sensitivities](fees.md)

Using a hypothetical 144,000 MWh daily limit, a $12/MWh marginal price differential and two days gives **$3,456,000 in estimated virtual exposure**. A partner also needs room for other account commitments and settlement obligations. The historical $524,648 drawdown measures trading losses, a separate question from credit allocation or cash needs. [Credit calculation and liquidity scenarios](submission-credit.md)

## A proposed partner review

1. **Reconcile the historical record.** Select routine and adverse days. Review data availability, price crossings, submitted quantities, fee schedules and deviations from the partner's settlement statements.
2. **Assess execution and capital.** Map the proposed portfolio to account and volume limits. Test partial awards, a rejected submission, changed auction prices, delayed receipts and correlated losses. Set limits and escalation procedures before any capital decision.
3. **Evaluate a fixed forward specification.** Agree on size, cutoff, benchmark and risk limits before observing outcomes. Independently timestamp proposed orders, preserve acknowledgments where available and reconcile every revision. Keep historical reconstruction and prospective evidence distinct.

CurrentIQ would retain its existing research and software. The partner would control market access, collateral, execution and risk approval. Both parties would agree on commercial terms and a separate decision to commit capital.

**James Kim, PhD · CurrentIQ LLC** · [james@currentiq.app](mailto:james@currentiq.app) · [currentiq.app](https://currentiq.app)

[Repository and verification instructions](../../README.md) · [Published coverage](../core/publication.json) · [File checksums](../../proof/records.sha256)
