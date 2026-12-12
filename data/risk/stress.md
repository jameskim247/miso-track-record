# CurrentIQ | MISO Core risk and stress tests

**The worst modeled drawdown was −$524,648.** A failed submission can create a larger loss in a single day when the other side still clears. The modeled profit cushion before any extra charges was **$0.416 per awarded MWh**.

This study covers 2,161 priced days from 2021-01-01 to 2026-12-03. It holds the historical sample fixed as new paper days are published. The 6× simulation assumes unchanged prices and proportional awards with no baseline price impact. Execution at this size remains unverified. See [submission and credit](../docs/submission-credit.md) and [fees](../docs/fees.md).

[Core daily results](../core/daily.csv) · [Historical cases](stress.csv) · [Daily paths](stress_daily.csv) · [Execution scenarios](execution_daily.csv)

## Historical losses

| Calendar days | From | Through | Modeled net P&L |
|---:|---|---|---:|
| 1 | 2022-12-04 | 2022-12-04 | −$338,857 |
| 5 | 2022-12-01 | 2022-12-05 | −$459,722 |
| 7 | 2022-12-01 | 2022-12-07 | −$465,054 |

Each rolling window requires consecutive priced days. June 1–2, 2023 are unpriced and excluded. The equity curve carries forward across this gap without estimating either result. Historical input coverage is incomplete before March 2024, including the two 2022 cases below.

### Featured cases

| Case | Operating dates | Days | Net P&L | Event drawdown | Peak | Trough | Recovered |
|---|---|---:|---:|---:|---|---|---|
| 2022 maximum drawdown | 2022-10-24 to 2022-12-12 | 50 | −$524,648 | −$524,648 | 2022-10-23 | 2022-12-12 | 2023-05-02 |
| Winter Storm Elliott | 2022-12-21 to 2022-12-26 | 6 | $134,590 | −$8,248 | 2022-12-22 | 2022-12-23 | 2022-12-24 |
| 2025 extended drawdown | 2025-04-27 to 2025-07-11 | 76 | −$213,494 | −$213,494 | 2025-04-26 | 2025-07-11 | 2025-08-13 |

**2022 maximum drawdown.** The largest single-day loss came on December 4. The decline ended on December 12, but the October peak was only regained the following May.

**Winter Storm Elliott.** Positive cumulative P&L over the six days masks a loss on December 23. The event recovered its local high on December 24 while the broader portfolio remained below its October peak. This window overlaps the first case’s recovery.

**2025 extended drawdown.** The 76-day decline was smaller than the 2022 decline but took longer to reach its trough.

Drawdown is cumulative net P&L less its running high, starting at zero. Recovery is the first close at or above the peak that preceded the event’s deepest loss. Event totals count only dates inside each window. The daily paths include the preceding peak as a zero reference for both extended declines and continue through recovery. Rows outside the window keep their Core daily values for reconciliation.

## Execution sensitivity

Core modeled 253,224,893.4 MWh submitted and 23,760,731.4 MWh awarded (9.38%). The baseline deducts $0.13 per awarded MWh. Each stress changes one assumption in isolation. The table shows the full historical path under each assumption, rounded to whole dollars and MWh.

| Scenario | Awarded MWh | Net P&L | Change | Maximum drawdown |
|---|---:|---:|---:|---:|
| Core baseline | 23,760,731 | $9,879,704 | $0 | −$524,648 |
| Additional $0.10/MWh | 23,760,731 | $7,503,631 | −$2,376,073 | −$580,469 |
| Additional $0.25/MWh | 23,760,731 | $3,939,521 | −$5,940,183 | −$895,938 |
| Additional $0.50/MWh | 23,760,731 | −$2,000,662 | −$11,880,366 | −$3,503,574 |
| Adverse DA move of $1/MWh | 23,686,493 | −$14,093,988 | −$23,973,692 | −$14,093,988 |
| Adverse DA move of $2/MWh | 23,625,375 | −$38,057,453 | −$47,937,158 | −$38,057,453 |
| Adverse DA move of $5/MWh | 23,499,117 | −$109,205,425 | −$119,085,129 | −$109,205,425 |
| Half of every award | 11,880,366 | $4,939,852 | −$4,939,852 | −$262,324 |
| Half of profitable awards | 17,772,722 | −$90,354,275 | −$100,233,980 | −$90,354,275 |
| All demand orders fail once | 23,755,659 | $7,571,597 | −$2,308,107 | −$2,728,057 |
| All supply orders fail once | 23,755,385 | $8,515,217 | −$1,364,487 | −$1,302,425 |
| One submission batch fails | 23,757,015 | $8,191,889 | −$1,687,815 | −$2,107,764 |
| One regional shock daily | 23,760,731 | $6,074,180 | −$3,805,524 | −$729,416 |
| Three simultaneous regional shocks daily | 23,760,731 | $4,560,326 | −$5,319,378 | −$786,296 |

**Charges.** The extra rates apply to all awarded volume and increase the market charges in the execution file. Prices and quantities stay fixed.

**Day-ahead (DA) prices.** The stress raises both DA clearing and settlement prices for demand and lowers both for supply. The model checks the original limits again, drops orders that cease to cross, applies the original limit protection to settlement, holds real-time prices fixed and recomputes fees. These simultaneous adverse moves by side measure slippage risk. They do not describe a single market-wide clearing price or predict actual impact.

**Partial awards.** One case halves all quantities after clearing, scaling both gross P&L and charges. The other halves only awards that earn a positive net spread and keeps losing awards intact. It uses realized outcomes deliberately to measure extreme adverse selection. Neither specifies a probability of partial clearing. [MISO’s virtual trading guide](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=11) discusses marginal partial awards.

### One-sided failures

| Single incident | Date | Baseline day | Stressed day | Change |
|---|---|---:|---:|---:|
| All demand orders fail once | 2022-12-23 | −$8,248 | −$2,316,356 | −$2,308,107 |
| All supply orders fail once | 2026-01-25 | $62,062 | −$1,302,425 | −$1,364,487 |
| One submission batch fails | 2022-12-23 | −$8,248 | −$1,696,064 | −$1,687,815 |

Each path changes only the day with the greatest loss relative to baseline for that failure type. The first two cases remove every submission on one side. The last removes one same-side batch of up to 1,000 locations grouped alphabetically. Unaffected orders still clear under the original assumptions. Failed orders receive no award and incur no fee. The resulting quantities represent submissions that survived the failure. These are retrospective stress selections, with no assumed failure frequency.

### Geographic concentration

| Repeated stress | Largest daily exposed MWh | Date | Change that day |
|---|---:|---|---:|
| One regional shock daily | 6,222.0 | 2021-05-09 | −$62,220 |
| Three simultaneous regional shocks daily | 7,582.2 | 2021-09-19 | −$75,822 |

Location-name prefixes serve as regional proxies. Within each group, hourly supply and demand awards offset one another. Summing absolute hourly imbalances gives that group’s exposed MWh. On every day the test moves real-time congestion against the net position by $10/MWh in the largest group, or simultaneously in the three largest groups. Awards and fees stay fixed. The direction can change each hour. These proxies do not identify physical constraints or simulate grid power flows.

## Settlement liquidity and credit

Suppose daily net losses must be funded immediately and positive receipts are unavailable throughout a delay. The largest gross cash outflow in each fully priced window gives the following illustrative reserve.

| Delay in days | From | Through | Gross debit reserve |
|---:|---|---|---:|
| 7 | 2022-12-01 | 2022-12-07 | $465,054 |
| 14 | 2022-11-29 | 2022-12-12 | $512,615 |
| 30 | 2022-11-05 | 2022-12-04 | $701,762 |

A separate credit illustration uses a 144,000 MWh virtual limit × $12/MWh assumed differential × 2 = **$3,456,000** under [MISO’s exposure formula](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=4). Actual collateral and cash needs depend on the applicable differential, invoice timing, outstanding balances, resettlements and other account obligations. The delay scenarios are hypothetical cash-flow tests. Adding these reserves to credit or drawdown can double count exposures.

## Verification scope

The [risk verifier](../../scripts/risk.py) reconstructs the event paths, worst windows, liquidity tests and scenario summaries. Each published daily scenario links to a Core row proof and reconciles gross P&L, modeled charges and net P&L. Volume columns sum the hourly MW quantities over the day, in MWh. The aggregate digest binds the frozen replay. Independent reproduction of individual order outcomes, rejected batches and location groups requires private execution inputs.
