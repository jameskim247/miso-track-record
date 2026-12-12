# CurrentIQ | MISO modeled fees and settlement

**Core · January 1, 2021 to December 3, 2026 · 6× historical simulation**

The baseline deducts **$0.13 for each awarded leg-MWh**. This fixed research assumption makes the calculation reproducible. Actual costs depend on settlement rates, activity and account-specific allocations. The model includes **zero price impact**.

## Reconciliation across 2,161 priced days

| Item | Calculation | Dollars |
| --- | --- | ---: |
| Gross modeled P&L | Price spreads including the single-block settlement adjustment | $12,968,599.260 |
| Modeled transaction fees | 23,760,731.4 awarded MWh × $0.13/MWh | −$3,088,895.082 |
| **Modeled net P&L** | **Gross less modeled transaction fees** | **$9,879,704.178** |

Every awarded side counts once. If 6 MW of virtual supply and 6 MW of virtual demand both clear for one hour, the fee applies to 12 MWh and totals $1.56. If only one clears, it totals $0.78. Unawarded quantities incur zero modeled fees. Gross and net are measured in dollars. Independent rounding can affect displayed totals.

## How an award becomes cash

1. **Quantity.** The simulation multiplies completed allocations by six without changing relative weights or prices. It applies the historical clearing rules at the reported market prices.
2. **Day-ahead auction.** At a connected location, supply clears if the day-ahead auction price exceeds its offer. Demand clears if the price falls below its bid. The replay grants a full modeled award on a strict crossing and none at equality. A missing auction price receives zero awards. Actual marginal blocks can clear partially. [MISO guide, pages 11–12](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=11)
3. **Settlement.** The model values supply at the day-ahead ex-post price minus the real-time price. It values demand at the reverse spread. For an award that turns uneconomic at the ex-post price, the single-block approximation uses the higher of offer and ex-post price for supply, or the lower of bid and ex-post price for demand. This adjustment enters gross P&L before the fee. MISO describes a separate make-whole mechanism. The model does not reproduce a participant statement. [MISO on ex-ante and ex-post pricing](https://help.misoenergy.org/knowledgebase/article/KA-01138/en-us)
4. **Aggregation.** Multiply each adjusted spread by its awarded MWh, sum the signed cash values and deduct the fixed fee on absolute awarded volume. Exclude both June 1 and June 2, 2023 in full because some crossings lack settlement prices.

MISO describes Schedules 17 and 24, revenue sufficiency guarantee distributions and possible constraint-management charges. A fixed rate cannot reconcile those allocations. The $0.13 rate serves as a proxy across the entire period. It has no independent validation against participant invoices. A partner should replace it with applicable monthly rates and statement-level charges, taking care to avoid double counting. [MISO guide, pages 7–9](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=7)

## How much additional cost can the portfolio absorb?

Each case adds the indicated cost to $0.13 on the same awards. For every priced day, subtract the added rate times that day's awarded MWh, then recalculate cumulative P&L and drawdown from zero.

| Added cost / awarded MWh | Added deduction | Modeled net P&L | Max drawdown | Positive complete months |
| --- | ---: | ---: | ---: | ---: |
| $0.00 | $0 | $9,879,704 | −$524,648 | 53 of 70 |
| $0.10 | $2,376,073 | $7,503,631 | −$580,469 | 50 of 70 |
| $0.25 | $5,940,183 | $3,939,521 | −$895,938 | 40 of 70 |
| $0.50 | $11,880,366 | −$2,000,662 | −$3,503,574 | 24 of 70 |

At unchanged prices and awards, dividing $9,879,704.178 by 23,760,731.4 MWh gives **$0.4158 per awarded MWh** of remaining margin. Including the baseline fee, the break-even total cost is approximately **$0.5458/MWh**. These averages can conceal substantial differences between hours and locations. Even $0.01/MWh of added cost removes $237,607.

## What could change the result?

Virtual orders enter the day-ahead auction. If a larger order changes prices, some previously profitable awards can disappear. An adverse shift therefore differs from a fixed cash deduction. The [stress analysis](../risk/stress.md) separately changes auction and settlement prices, rechecks awards, and examines partial fills and submission failures. [MISO discussion of price formation](https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf#page=12)

The baseline excludes execution impact, financing, overhead and other participant-specific costs. It also lacks actual settlement revisions. Prospective evaluation should preserve the original award, all later statements and the accounting bridge from market cash flows to realized costs.

[Investor overview](miso-investor-overview.md) · [Reconciliation](../core/reconciliation.csv) · [Daily results](../core/daily.csv) · [Credit and liquidity](submission-credit.md)
