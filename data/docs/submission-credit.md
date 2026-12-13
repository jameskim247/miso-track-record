# CurrentIQ | MISO submission, credit and liquidity

**Agreement + cap · Historical simulation through December 3, 2026 · 2× quantities**

At the displayed scale the portfolio submits up to **11,928 gross MW in one hour** and **233,826 gross MWh in one day**. With a hypothetical daily limit of 288,000 MWh and a $12/MWh marginal price differential, the MISO illustration yields **$6,912,000 of estimated virtual exposure**. No participant account or actual credit records underlie this calculation.

## From proposed MW to awarded MWh

The simulation sizes the portfolio at twice the capped allocations before evaluating awards. For each hourly leg, 1 MW submitted for one hour contributes 1 MWh. Gross volume adds both sides without offsetting them. The ledger's `placed_mw` and `awarded_mw` fields sum these hourly quantities, so their daily totals represent MWh.

| Daily gross volume | Median | Maximum | Total over 2,161 priced days |
| --- | ---: | ---: | ---: |
| Submitted MWh | 124,270.8 | 233,826 | 266,981,769.6 |
| Awarded MWh | 8,445.6 | 18,837.6 | 19,023,489.6 |

Awarded volume divided by submitted volume gives a **7.13%** aggregate fill rate. A low realized fill rate does not reduce a configured limit in the illustration. Both the peak submission and the large difference between placed and awarded volume warrant review. Larger orders could alter day-ahead prices or clear partially. [MISO virtual trading guide, pages 11–12](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=11)

The research check also sums, across locations, the larger of daily submitted demand and supply at each location. Its highest value was 227,016 MWh. This diagnostic differs from gross submitted MWh because a location can have both directions over the day. The example below uses the full configured limit. A partner should confirm the applicable volume checks before submission.

## What drives the credit estimate?

MISO's onboarding guide expresses estimated virtual transaction exposure as the configured virtual MWh limit multiplied by the applicable marginal price differential for two days. A larger allocation may take effect only on the following day. [MISO credit allocation guide, page 4](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=4)

| Illustrative daily limit | Assumed differential | Exposure period | Estimated virtual exposure |
| ---: | ---: | ---: | ---: |
| 227,016 MWh | $12/MWh | 2 days | $5,448,384 |
| 233,826 MWh | $12/MWh | 2 days | $5,611,824 |
| **288,000 MWh** | **$12/MWh** | **2 days** | **$6,912,000** |
| 288,000 MWh | $16/MWh | 2 days | $9,216,000 |

Each additional $1/MWh in the assumed differential increases the displayed-scale estimate by $576,000. The differentials are scenarios, with no claim about an actual current or historical account rate. Confirm the live limit, price differential, total potential exposure, other trading commitments, collateral and payment timing with the participant.

## Cash needs and losses

The two-day multiplier in the credit formula does not imply two-day cash settlement. MISO's onboarding guide describes an initial statement seven days after the operating day and a weekly invoice cycle. Confirm current schedules, revisions and settlement deadlines with the participant. [MISO settlement guide, page 7](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=7)

The following stress test assumes immediate payment of daily net losses while receipts are delayed. For each horizon it finds the largest sum of losing days in a rolling window, with no offset from profitable days during that window.

| Assumed delay | Window of largest debits | Gross daily losses to fund |
| ---: | --- | ---: |
| 7 days | September 13 to 19, 2021 | $475,438 |
| 14 days | September 6 to 19, 2021 | $597,399 |
| 30 days | March 27 to April 25, 2021 | $681,147 |

The **$448,450 historical maximum drawdown** measures a decline in cumulative modeled P&L at daily closes. The table measures how much cash would cover losing days under a delay assumption. The virtual exposure calculation measures a credit allocation. Adding these amounts mechanically could double count overlapping exposures. None establishes a sufficient capital base or bounds future losses.

## Controls for a partner evaluation

- Confirm eligible locations, account permissions, daily and hourly limits, credit headroom and the applicable bid deadline before committing orders.
- Reconcile each proposed submission with its acceptance and every subsequent award. Stop and investigate rejected or missing batches before proceeding where possible. An intended offset can fail on either side.
- Keep the original decision timestamp, award records and all settlement revisions. Assign escalation rights for concentrated exposure, adverse price changes and cash shortfalls.
- Independently verify the participant's volume and risk limits at smaller size before considering an increase. The illustrated portfolio capacity remains untested.

[Investor overview](miso-investor-overview.md) · [Execution by day](../risk/execution_daily.csv) · [Stress scenarios](../risk/stress.md) · [Fee assumptions](fees.md)
