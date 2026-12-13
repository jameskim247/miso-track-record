# CurrentIQ | MISO Agreement + cap risk and stress tests

**The worst modeled drawdown was −$448,450.** A failed submission can create a larger loss in a single day when the other side still clears. The modeled profit cushion before any extra charges was **$0.620 per awarded MWh**.

This study covers 2,161 priced days from 2021-01-01 to 2026-12-03. It holds the historical sample fixed as new paper days are published. The simulation doubles capped Agreement quantities and assumes unchanged prices and proportional awards with no baseline price impact. Execution at this size remains unverified. See [submission and credit](../docs/submission-credit.md) and [fees](../docs/fees.md).

[Agreement + cap daily results](../core/daily.csv) · [Historical cases](stress.csv) · [Daily paths](stress_daily.csv) · [Execution scenarios](execution_daily.csv)

## Historical losses

| Calendar days | From | Through | Modeled net P&L |
|---:|---|---|---:|
| 1 | 2021-09-16 | 2021-09-16 | −$238,552 |
| 5 | 2021-09-15 | 2021-09-19 | −$311,587 |
| 7 | 2021-09-13 | 2021-09-19 | −$289,998 |

Each rolling window requires consecutive priced days. June 1–2, 2023 are unpriced and excluded. The equity curve carries forward across this gap without estimating either result. Historical input coverage is incomplete before March 2024, including the 2021 and 2022 cases below.

### Featured cases

| Case | Operating dates | Days | Net P&L | Event drawdown | Peak | Trough | Recovered |
|---|---|---:|---:|---:|---|---|---|
| 2021 maximum drawdown | 2021-08-16 to 2021-09-19 | 35 | −$448,450 | −$448,450 | 2021-08-15 | 2021-09-19 | 2021-11-12 |
| Winter Storm Elliott | 2022-12-21 to 2022-12-26 | 6 | $253,401 | −$32,540 | 2022-12-22 | 2022-12-23 | 2022-12-24 |
| 2025 June drawdown | 2025-06-21 to 2025-06-24 | 4 | −$206,394 | −$206,394 | 2025-06-20 | 2025-06-24 | 2025-08-14 |

**2021 maximum drawdown.** The portfolio fell from its August 15 high through September 19. September 16 was the worst daily loss in the full record. The portfolio recovered on November 12.

**Winter Storm Elliott.** The six-day gain included a December 23 loss. The portfolio recovered its December 22 high on December 24.

**2025 June drawdown.** The four-day decline ended on June 24. The portfolio returned to its prior high on August 14.

Drawdown is cumulative net P&L less its running high, starting at zero. Recovery is the first close at or above the peak that preceded the event’s deepest loss. Event totals count only dates inside each window. The daily paths include the preceding peak as a zero reference for both extended declines and continue through recovery. Rows outside the window keep their Agreement + cap daily values for reconciliation.

## Execution sensitivity

Agreement + cap modeled 266,981,769.6 MWh submitted and 19,023,489.6 MWh awarded (7.13%). The baseline deducts $0.13 per awarded MWh. Each stress changes one assumption in isolation. The table shows the full historical path under each assumption, rounded to whole dollars and MWh.

| Scenario | Awarded MWh | Net P&L | Change | Maximum drawdown |
|---|---:|---:|---:|---:|
| Agreement + cap baseline | 19,023,490 | $11,788,606 | $0 | −$448,450 |
| Additional $0.10/MWh | 19,023,490 | $9,886,257 | −$1,902,349 | −$477,513 |
| Additional $0.25/MWh | 19,023,490 | $7,032,734 | −$4,755,872 | −$521,109 |
| Additional $0.50/MWh | 19,023,490 | $2,276,862 | −$9,511,745 | −$987,624 |
| Adverse spread move of $1/MWh | 19,023,490 | −$7,234,883 | −$19,023,490 | −$7,234,883 |
| Adverse spread move of $2/MWh | 19,023,490 | −$26,258,373 | −$38,046,979 | −$26,258,373 |
| Adverse spread move of $5/MWh | 19,023,490 | −$83,328,842 | −$95,117,448 | −$83,328,842 |
| Half of every award | 9,511,745 | $5,894,303 | −$5,894,303 | −$224,225 |
| Half of profitable awards | 14,139,118 | −$61,699,457 | −$73,488,064 | −$61,699,457 |
| All demand orders fail once | 19,019,950 | $10,328,374 | −$1,460,232 | −$1,435,210 |
| All supply orders fail once | 19,019,806 | $10,806,421 | −$982,186 | −$969,832 |
| One submission batch fails | 19,020,874 | $10,596,573 | −$1,192,033 | −$1,167,011 |
| One regional shock daily | 19,023,490 | $7,913,662 | −$3,874,944 | −$816,091 |
| Three simultaneous regional shocks daily | 19,023,490 | $6,102,202 | −$5,686,404 | −$1,025,611 |

**Charges.** The extra rates apply to all awarded volume and increase the market charges in the execution file. Prices and quantities stay fixed.

**Adverse spreads.** Reduce the signed gross spread on every awarded MWh by $1, $2 or $5 and keep awards and fees fixed. These sensitivities do not rerun the auction, model limit protection under new prices or predict price impact. Historical auction inputs for a full repricing are incomplete.

**Partial awards.** One case halves all quantities after clearing, scaling both gross P&L and charges. The other halves only awards that earn a positive net spread and keeps losing awards intact. It uses realized outcomes deliberately to measure extreme adverse selection. Neither specifies a probability of partial clearing. [MISO’s virtual trading guide](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=11) discusses marginal partial awards.

### One-sided failures

| Single incident | Date | Baseline day | Stressed day | Change |
|---|---|---:|---:|---:|
| All demand orders fail once | 2026-01-24 | $29,635 | −$1,430,597 | −$1,460,232 |
| All supply orders fail once | 2026-01-25 | $67,694 | −$914,492 | −$982,186 |
| One submission batch fails | 2026-01-24 | $29,635 | −$1,162,398 | −$1,192,033 |

Each path changes only the day with the greatest loss relative to baseline for that failure type. The first two cases remove every submission on one side. The last removes one same-side batch of up to 1,000 locations grouped alphabetically. Unaffected orders still clear under the original assumptions. Failed orders receive no award and incur no fee. The resulting quantities represent submissions that survived the failure. These are retrospective stress selections, with no assumed failure frequency.

### Geographic concentration

| Repeated stress | Largest daily exposed MWh | Date | Change that day |
|---|---:|---|---:|
| One regional shock daily | 8,085.6 | 2021-09-19 | −$80,856 |
| Three simultaneous regional shocks daily | 10,437.6 | 2021-09-19 | −$104,376 |

Location-name prefixes serve as regional proxies. Within each group, hourly supply and demand awards offset one another. Summing absolute hourly imbalances gives that group’s exposed MWh. On every day the test moves real-time congestion against the net position by $10/MWh in the largest group, or simultaneously in the three largest groups. Awards and fees stay fixed. The direction can change each hour. These proxies do not identify physical constraints or simulate grid power flows.

## Settlement liquidity and credit

Suppose daily net losses must be funded immediately and positive receipts are unavailable throughout a delay. The largest gross cash outflow in each fully priced window gives the following illustrative reserve.

| Delay in days | From | Through | Gross debit reserve |
|---:|---|---|---:|
| 7 | 2021-09-13 | 2021-09-19 | $475,438 |
| 14 | 2021-09-06 | 2021-09-19 | $597,399 |
| 30 | 2021-03-27 | 2021-04-25 | $681,147 |

A separate credit illustration uses a 288,000 MWh virtual limit × $12/MWh assumed differential × 2 = **$6,912,000** under [MISO’s exposure formula](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=4). Actual collateral and cash needs depend on the applicable differential, invoice timing, outstanding balances, resettlements and other account obligations. The delay scenarios are hypothetical cash-flow tests. Adding these reserves to credit or drawdown can double count exposures.

## Verification scope

The [risk verifier](../../scripts/risk.py) reconstructs the event paths, worst windows, liquidity tests and scenario summaries. Each published daily scenario links to a Agreement + cap row proof and reconciles gross P&L, modeled charges and net P&L. Volume columns sum the hourly MW quantities over the day, in MWh. The aggregate digest binds the frozen replay. Independent reproduction of individual order outcomes, rejected batches and location groups requires private execution inputs.
