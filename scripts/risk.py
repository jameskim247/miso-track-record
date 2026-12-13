"""Verify the frozen, aggregate Agreement + cap stress study without third-party packages.

Run scripts/verify.py for full publication checks. For a rebuild, run
python scripts/risk.py --build path/to/scenarios.csv from the repository root.
Input columns match execution_daily.csv, omitting source_proof_id and splitting
market_charges into market_charges and extra_cost. The published aggregate
execution_daily.csv also works as input. Both forms are bound to the same
replay digest. Forward publication does not move the historical end date.
"""

import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal as D
import hashlib
import io
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RISK = ROOT / "data" / "risk"
EXECUTION = RISK / "execution_daily.csv"
START, END = "2021-01-01", "2026-12-03"
GAPS = {"2023-06-01", "2023-06-02"}
# SHA-256 of the normalized private replay aggregates, before daily proof links.
AGGREGATE_SHA = "8ad7e8edbd2ed9ba625ffef77db4febf65b8ce110182241c67731993877fecce"
CASES = (
    ("drawdown-2021", "2021 maximum drawdown", "2021-08-16", "2021-09-19"),
    ("elliott-2022", "Winter Storm Elliott", "2022-12-21", "2022-12-26"),
    ("drawdown-2025", "2025 June drawdown", "2025-06-21", "2025-06-24"),
)
SCENARIOS = {
    "baseline": "Agreement + cap baseline",
    "cost_10c": "Additional $0.10/MWh",
    "cost_25c": "Additional $0.25/MWh",
    "cost_50c": "Additional $0.50/MWh",
    "spread_adverse_1": "Adverse spread move of $1/MWh",
    "spread_adverse_2": "Adverse spread move of $2/MWh",
    "spread_adverse_5": "Adverse spread move of $5/MWh",
    "half_awards": "Half of every award",
    "half_winning_awards": "Half of profitable awards",
    "reject_buy": "All demand orders fail once",
    "reject_sell": "All supply orders fail once",
    "reject_batch": "One submission batch fails",
    "congestion_1": "One regional shock daily",
    "congestion_3": "Three simultaneous regional shocks daily",
}
INPUT = "scenario,date,placed_mw,awarded_mw,gross_pnl,market_charges,extra_cost,pnl"
EXEC = "scenario,date,placed_mw,awarded_mw,gross_pnl,market_charges,pnl,source_proof_id"
STRESS = ("case_id,case_name,start_date,end_date,calendar_days,placed_mw,awarded_mw,gross_pnl,"
          "pnl,max_pnl_drawdown,worst_date,worst_day_pnl,peak_date,trough_date,recovery_date")
DAILY = ("case_id,date,in_case_window,placed_mw,awarded_mw,gross_pnl,pnl,cumulative_pnl,"
         "pnl_drawdown,source_proof_id")
MISO = "https://cdn.misoenergy.org/Virtual%20Trading%20In%20MISO624133.pdf"
FEE = D("0.13")


def require(test, message):
    if not test:
        raise ValueError(f"Agreement + cap risk study: {message}")


def shift(day, n):
    return (date.fromisoformat(day) + timedelta(days=n)).isoformat()


def csv_text(header, rows):
    buf = io.StringIO(newline="")
    buf.write(header + "\n")
    writer = csv.writer(buf, lineterminator="\n")
    for values in rows:
        writer.writerow(f"{v:.6f}" if isinstance(v, D) else v for v in values)
    return buf.getvalue()


def core_history():
    with (ROOT / "data" / "core" / "daily.csv").open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if START <= r["date"] <= END]
    require([r["date"] for r in rows] == [shift(START, i) for i in range(2163)],
            "historical dates or order")
    core = {}
    for r in rows:
        day = r["date"]
        if day in GAPS:
            require(not r["pnl"], f"{day} must remain unpriced")
            continue
        placed, award, gross, net = [D(r[k]) for k in ("placed_mw", "awarded_mw", "gross_pnl", "pnl")]
        require(gross - award * FEE == net and len(r["proof_id"]) == 64, day)
        core[day] = placed, award, gross, net, r["proof_id"]
    require(len(core) == 2161 and sum(v[3] for v in core.values()) == D("11788606.440"),
            "historical baseline")
    return core


def execution(core, path):
    table = []
    series = {k: {} for k in SCENARIOS}
    canonical = hashlib.sha256((INPUT + "\n").encode("ascii"))
    with path.open(encoding="utf-8", newline="") as f:
        source = csv.DictReader(f)
        header = ",".join(source.fieldnames)
        require(header in (INPUT, EXEC), "unexpected execution schema")
        for r in source:
            key, t = r["scenario"], r["date"]
            require(key in SCENARIOS and t in core and t not in series[key], (key, t))
            p, a, gross, charge, net = [D(r[k]) for k in
                                         ("placed_mw", "awarded_mw", "gross_pnl", "market_charges", "pnl")]
            fee = a * FEE
            if header == INPUT:
                require(charge == fee, (key, t, "fee"))
                charge += D(r["extra_cost"])
            extra = charge - fee
            rate = D(key[5:-1]) / 100 if key.startswith("cost_") else D(0)
            require(extra == rate * a and gross - charge == net, (key, t, "cost"))
            b, q, g, value, proof = core[t]
            require(0 <= a <= min(p, q) and p <= b, (key, t, "volume"))
            if key.startswith("reject_"):
                if p == b:
                    require((a, gross, net) == (q, g, value), (key, t))
                else:
                    require(net < value and a < q, (key, t))
            else:
                require(p == b, (key, t))
                if key == "baseline" or rate:
                    require((a, gross) == (q, g), (key, t))
                elif key == "half_awards":
                    require((2 * a, 2 * gross) == (q, g), (key, t))
                elif key == "half_winning_awards":
                    require(q / 2 <= a <= q and net <= value, (key, t))
                elif key.startswith("spread_adverse_"):
                    require(a == q and net == value - D(key.split("_")[-1])*q, (key, t, "spread"))
                elif key.startswith("congestion_"):
                    require(a == q and 0 <= value - net <= 10 * a, (key, t))
            line = f"{key},{t},{p:.1f},{a:.1f},{gross:.3f},{fee:.3f},{extra:.3f},{net:.3f}\n"
            require(p * 10 == int(p * 10) and a * 10 == int(a * 10)
                    and gross * 1000 == int(gross * 1000), (key, t, "precision"))
            canonical.update(line.encode("ascii"))
            series[key][t] = (a, net)
            table.append((key, t, p, a, gross, charge, net, proof))
    require(canonical.hexdigest() == AGGREGATE_SHA, "execution replay digest")
    for key, values in series.items():
        require(list(values) == list(core), (key, "calendar"))
        if key.startswith("reject_"):
            require(sum(v[1] != core[t][3] for t, v in values.items()) == 1, (key, "rejection"))
    for t, v in core.items():
        a1, a2, a5 = (series[f"spread_adverse_{n}"][t][0] for n in (1, 2, 5))
        require(a5 <= a2 <= a1 <= v[1], (t, "adverse awards"))
        require(series["congestion_3"][t][1] <= series["congestion_1"][t][1], (t, "congestion"))
    return series, csv_text(EXEC, table)


def events(core):
    cases, details = [], []
    for code, name, start, end in CASES:
        prior = shift(start, -1)
        if code != "elliott-2022":
            details.append((code, prior, "false", *core[prior][:4], D(0), D(0), core[prior][4]))
        balance = high = target = minimum = D(0)
        peak = high_day = prior
        recovery = trough = ""
        window = []
        t = start
        while t <= end or not recovery:
            require(t in core, (code, "incomplete recovery"))
            p, a, g, net, proof = core[t]
            balance += net
            if balance >= high:
                high, high_day = balance, t
            dd = balance - high
            if t <= end:
                window.append(t)
                if dd < minimum:
                    minimum, trough, peak, target, recovery = dd, t, high_day, high, ""
            if trough and t > trough and not recovery and balance >= target:
                recovery = t
            details.append((code, t, str(t <= end).lower(), p, a, g, net, balance, dd, proof))
            t = shift(t, 1)
        sums = [sum(core[t][i] for t in window) for i in range(4)]
        worst = min(window, key=lambda t: core[t][3])
        cases.append((code, name, start, end, len(window), *sums, minimum, worst,
                      core[worst][3], peak, trough, recovery))
    return cases, csv_text(STRESS, cases), csv_text(DAILY, details)


def window(core, n, debits=False):
    days = list(core)
    values = [min(v[3], 0) if debits else v[3] for v in core.values()]
    return min((sum(values[i:i+n]), t, days[i+n-1]) for i, t in enumerate(days[:-n+1] if n > 1 else days)
               if shift(t, n-1) == days[i+n-1])


def metrics(values):
    balance = high = mdd = volume = D(0)
    for a, net in values.values():
        volume += a
        balance += net
        high = max(balance, high)
        mdd = min(mdd, balance - high)
    return volume, balance, mdd


def usd(x):
    return ("−" if x < 0 else "") + f"${abs(x):,.0f}"


def report(core, cases, series):
    priced = len(core)
    volume, net, mdd = metrics(series["baseline"])
    placed = sum(v[0] for v in core.values())
    require(mdd == cases[0][9] == D("-448449.708"), "maximum drawdown")
    worst_rows = []
    for days in (1, 5, 7):
        val, start, end = window(core, days)
        worst_rows.append(f"| {days} | {start} | {end} | {usd(val)} |")
    case_rows = []
    for _, name, start, end, n, _, _, _, pnl, dd, _, _, peak, trough, recovery in cases:
        case_rows.append(f"| {name} | {start} to {end} | {n} | {usd(pnl)} | {usd(dd)} | {peak} | {trough} | {recovery} |")
    scenario_rows, incident_rows, geo_rows, reserve_rows = [], [], [], []
    for key, label in SCENARIOS.items():
        values = series[key]
        awarded, result, drawdown = metrics(values)
        scenario_rows.append(f"| {label} | {awarded:,.0f} | {usd(result)} | {usd(result-net)} | {usd(drawdown)} |")
        if key.startswith("reject_"):
            t = next(day for day, (_, x) in values.items() if x != core[day][3])
            actual = core[t][3]
            stressed = values[t][1]
            incident_rows.append(f"| {label} | {t} | {usd(actual)} | {usd(stressed)} | {usd(stressed-actual)} |")
        if key.startswith("congestion_"):
            risk = {t: (core[t][3] - x) / 10 for t, (_, x) in values.items()}
            t = max(risk, key=risk.get)
            geo_rows.append(f"| {label} | {risk[t]:,.1f} | {t} | {usd(-10*risk[t])} |")
    for n in (7, 14, 30):
        amount, start, end = window(core, n, debits=True)
        reserve_rows.append(f"| {n} | {start} | {end} | {usd(-amount)} |")

    return f"""# CurrentIQ | MISO Agreement + cap risk and stress tests

**The worst modeled drawdown was {usd(mdd)}.** A failed submission can create a larger loss in a single day when the other side still clears. The modeled profit cushion before any extra charges was **${net/volume:.3f} per awarded MWh**.

This study covers {priced:,} priced days from {START} to {END}. It holds the historical sample fixed as new paper days are published. The simulation doubles capped Agreement quantities and assumes unchanged prices and proportional awards with no baseline price impact. Execution at this size remains unverified. See [submission and credit](../docs/submission-credit.md) and [fees](../docs/fees.md).

[Agreement + cap daily results](../core/daily.csv) · [Historical cases](stress.csv) · [Daily paths](stress_daily.csv) · [Execution scenarios](execution_daily.csv)

## Historical losses

| Calendar days | From | Through | Modeled net P&L |
|---:|---|---|---:|
{chr(10).join(worst_rows)}

Each rolling window requires consecutive priced days. June 1–2, 2023 are unpriced and excluded. The equity curve carries forward across this gap without estimating either result. Historical input coverage is incomplete before March 2024, including the 2021 and 2022 cases below.

### Featured cases

| Case | Operating dates | Days | Net P&L | Event drawdown | Peak | Trough | Recovered |
|---|---|---:|---:|---:|---|---|---|
{chr(10).join(case_rows)}

**2021 maximum drawdown.** The portfolio fell from its August 15 high through September 19. September 16 was the worst daily loss in the full record. The portfolio recovered on November 12.

**Winter Storm Elliott.** The six-day gain included a December 23 loss. The portfolio recovered its December 22 high on December 24.

**2025 June drawdown.** The four-day decline ended on June 24. The portfolio returned to its prior high on August 14.

Drawdown is cumulative net P&L less its running high, starting at zero. Recovery is the first close at or above the peak that preceded the event’s deepest loss. Event totals count only dates inside each window. The daily paths include the preceding peak as a zero reference for both extended declines and continue through recovery. Rows outside the window keep their Agreement + cap daily values for reconciliation.

## Execution sensitivity

Agreement + cap modeled {placed:,.1f} MWh submitted and {volume:,.1f} MWh awarded ({volume/placed:.2%}). The baseline deducts $0.13 per awarded MWh. Each stress changes one assumption in isolation. The table shows the full historical path under each assumption, rounded to whole dollars and MWh.

| Scenario | Awarded MWh | Net P&L | Change | Maximum drawdown |
|---|---:|---:|---:|---:|
{chr(10).join(scenario_rows)}

**Charges.** The extra rates apply to all awarded volume and increase the market charges in the execution file. Prices and quantities stay fixed.

**Adverse spreads.** Reduce the signed gross spread on every awarded MWh by $1, $2 or $5 and keep awards and fees fixed. These sensitivities do not rerun the auction, model limit protection under new prices or predict price impact. Historical auction inputs for a full repricing are incomplete.

**Partial awards.** One case halves all quantities after clearing, scaling both gross P&L and charges. The other halves only awards that earn a positive net spread and keeps losing awards intact. It uses realized outcomes deliberately to measure extreme adverse selection. Neither specifies a probability of partial clearing. [MISO’s virtual trading guide]({MISO}#page=11) discusses marginal partial awards.

### One-sided failures

| Single incident | Date | Baseline day | Stressed day | Change |
|---|---|---:|---:|---:|
{chr(10).join(incident_rows)}

Each path changes only the day with the greatest loss relative to baseline for that failure type. The first two cases remove every submission on one side. The last removes one same-side batch of up to 1,000 locations grouped alphabetically. Unaffected orders still clear under the original assumptions. Failed orders receive no award and incur no fee. The resulting quantities represent submissions that survived the failure. These are retrospective stress selections, with no assumed failure frequency.

### Geographic concentration

| Repeated stress | Largest daily exposed MWh | Date | Change that day |
|---|---:|---|---:|
{chr(10).join(geo_rows)}

Location-name prefixes serve as regional proxies. Within each group, hourly supply and demand awards offset one another. Summing absolute hourly imbalances gives that group’s exposed MWh. On every day the test moves real-time congestion against the net position by $10/MWh in the largest group, or simultaneously in the three largest groups. Awards and fees stay fixed. The direction can change each hour. These proxies do not identify physical constraints or simulate grid power flows.

## Settlement liquidity and credit

Suppose daily net losses must be funded immediately and positive receipts are unavailable throughout a delay. The largest gross cash outflow in each fully priced window gives the following illustrative reserve.

| Delay in days | From | Through | Gross debit reserve |
|---:|---|---|---:|
{chr(10).join(reserve_rows)}

A separate credit illustration uses a 288,000 MWh virtual limit × $12/MWh assumed differential × 2 = **$6,912,000** under [MISO’s exposure formula]({MISO}#page=4). Actual collateral and cash needs depend on the applicable differential, invoice timing, outstanding balances, resettlements and other account obligations. The delay scenarios are hypothetical cash-flow tests. Adding these reserves to credit or drawdown can double count exposures.

## Verification scope

The [risk verifier](../../scripts/risk.py) reconstructs the event paths, worst windows, liquidity tests and scenario summaries. Each published daily scenario links to a Agreement + cap row proof and reconciles gross P&L, modeled charges and net P&L. Volume columns sum the hourly MW quantities over the day, in MWh. The aggregate digest binds the frozen replay. Independent reproduction of individual order outcomes, rejected batches and location groups requires private execution inputs.
"""


def render(path):
    core = core_history()
    cases, summary, details = events(core)
    series, executions = execution(core, path)
    return {
        "stress.csv": summary,
        "stress_daily.csv": details,
        "execution_daily.csv": executions,
        "stress.md": report(core, cases, series),
    }


def verify():
    for filename, expected in render(EXECUTION).items():
        require((RISK / filename).read_text(encoding="utf-8") == expected, filename)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, help="rebuild using frozen aggregate scenario rows")
    args = parser.parse_args()
    if args.build:
        files = render(args.build)
        RISK.mkdir(parents=True, exist_ok=True)
        for filename, content in files.items():
            (RISK / filename).write_bytes(content.encode("utf-8"))
    verify()
    print("Agreement + cap risk study verified.")
