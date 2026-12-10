#!/usr/bin/env python3
"""Required revenue for owner-supervised compute; no provider income forecast."""
import argparse
import csv
import json
from decimal import Decimal as D, ROUND_CEILING
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT_HOURS = 12
REPORT_YEARS = 1
REPORT_OWNER_MINUTES = (0, 5, 15)
ORDER_OWNER_MINUTES = (0, 5)
ORDER_PORTFOLIOS = ("one_pgx", "pgx_pair", "fleet_mac_net")


def dec(value):
    return D(str(value))


def read_inputs():
    cfg = json.loads((HERE / "economics-inputs.json").read_text())
    baseline = json.loads((HERE / cfg["baseline_inputs"]).read_text())
    return cfg, baseline


def validate_inputs(cfg):
    anchors = (
        ("offered_hours_per_day", (REPORT_HOURS,)),
        ("capital_recovery_years", (REPORT_YEARS,)),
        ("owner_minutes_per_day", REPORT_OWNER_MINUTES),
    )
    for key, required in anchors:
        values = cfg[key]
        if not isinstance(values, list) or not values:
            raise ValueError(f"{key} must be a non-empty list of numbers")
        missing = [value for value in required if value not in values]
        if missing:
            raise ValueError(f"The focused report requires {key} to include {missing}")
        if len(set(values)) != len(values):
            raise ValueError(f"{key} must not contain duplicate scenarios")
    if any(not 0 < hours <= 24 for hours in cfg["offered_hours_per_day"]):
        raise ValueError("Offered hours must be in (0,24]")
    if any(years <= 0 for years in cfg["capital_recovery_years"]):
        raise ValueError("Capital recovery years must be positive")
    if any(minutes < 0 for minutes in cfg["owner_minutes_per_day"]):
        raise ValueError("Owner minutes must be non-negative")
    for key in ("owner_eur_per_hour_assumption", "fixed_agent_budget_eur_per_month_assumption"):
        if dec(cfg[key]) < 0:
            raise ValueError(f"{key} must be non-negative")
    if not cfg["service_order_examples"]:
        raise ValueError("At least one service-order example is required")
    for example in cfg["service_order_examples"]:
        if not D(0) <= dec(example["fee_fraction"]) < D(1):
            raise ValueError("Platform fee fraction must be in [0,1)")
        if dec(example["non_power_variable_cost_eur_assumption"]) < 0:
            raise ValueError("Non-power variable cost must be non-negative")


def portfolios(b):
    pgx = dec(b["pgx"]["purchase_cost_eur_user_basis"])
    net = dec(b["mac"]["purchase_cost_eur_net"])
    gross = dec(b["mac"]["purchase_cost_eur_gross"])
    return [
        ("one_pgx", 1, 0, pgx / 2),
        ("pgx_pair", 2, 0, pgx),
        ("mac_net", 0, 1, net),
        ("mac_gross", 0, 1, gross),
        ("fleet_mac_net", 2, 1, pgx + net),
        ("fleet_mac_gross", 2, 1, pgx + gross),
    ]


def calculate(cfg, b):
    validate_inputs(cfg)
    tariff = dec(b["electricity"]["eur_per_kwh_gross"])
    active = dec(cfg["active_fraction_for_power_only"])
    if not D(0) <= active <= D(1):
        raise ValueError("Power activity must be between zero and one")
    mean_w = {}
    for kind in ("pgx", "mac"):
        idle = dec(b[kind]["idle_w_assumption"])
        mean_w[kind] = idle + active * (dec(b[kind]["load_w_assumption"]) - idle)
    rows = []
    for name, npgx, nmac, capital in portfolios(b):
        for hours in cfg["offered_hours_per_day"]:
            annual_hours = dec(hours) * 365
            power = annual_hours * (npgx * mean_w["pgx"] + nmac * mean_w["mac"]) / 1000 * tariff / 12
            for years in cfg["capital_recovery_years"]:
                capital_month = capital / (dec(years) * 12)
                for minutes in cfg["owner_minutes_per_day"]:
                    labor_hours = dec(minutes) * 365 / 60 / 12
                    labor = labor_hours * dec(cfg["owner_eur_per_hour_assumption"])
                    agent = dec(cfg["fixed_agent_budget_eur_per_month_assumption"])
                    cash = capital_month + power + agent
                    rows.append(dict(
                        portfolio=name, pgx_count=npgx, mac_count=nmac,
                        capital_eur=capital, target_years=years,
                        offered_hours_per_day=hours,
                        power_active_fraction=active,
                        owner_minutes_per_day=minutes,
                        owner_hours_per_month=labor_hours,
                        electricity_eur_per_month=power,
                        fixed_agent_budget_eur_per_month=agent,
                        owner_time_value_eur_per_month=labor,
                        capital_recovery_eur_per_month=capital_month,
                        required_worker_cash_payout_eur_per_month=cash,
                        required_worker_payout_with_time_eur_per_month=cash + labor,
                    ))
    orders = []
    for r in rows:
        if r["portfolio"] not in ORDER_PORTFOLIOS or r["offered_hours_per_day"] != REPORT_HOURS or r["target_years"] != REPORT_YEARS or r["owner_minutes_per_day"] not in ORDER_OWNER_MINUTES:
            continue
        for example in cfg["service_order_examples"]:
            price = dec(example["customer_price_eur_equivalent_assumption"])
            variable = dec(example["non_power_variable_cost_eur_assumption"])
            contribution = price * (1 - dec(example["fee_fraction"])) - variable
            if contribution <= 0:
                raise ValueError("Order contribution must be positive")
            required = r["required_worker_payout_with_time_eur_per_month"]
            count = (required / contribution).to_integral_value(rounding=ROUND_CEILING)
            orders.append(dict(
                example=example["name"], portfolio=r["portfolio"],
                owner_minutes_per_day=r["owner_minutes_per_day"],
                customer_price_eur_equivalent=price,
                platform_fee_fraction=dec(example["fee_fraction"]),
                non_power_variable_cost_eur=variable,
                contribution_per_accepted_order_eur=contribution,
                monthly_target_after_variable_costs_eur=required,
                required_accepted_paid_orders_per_month=count,
            ))
    return rows, orders


def write_csv(name, rows):
    with (HERE / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: str(v.quantize(D("0.000001"))) if isinstance(v, D) else v for k, v in row.items()})


def money(x):
    return f"{x:,.2f}"


def number(x):
    return format(dec(x).normalize(), "f")


def report(cfg, b, rows, orders):
    active = dec(cfg["active_fraction_for_power_only"])
    mean_w = {
        kind: dec(b[kind]["idle_w_assumption"]) + active * (
            dec(b[kind]["load_w_assumption"]) - dec(b[kind]["idle_w_assumption"])
        )
        for kind in ("pgx", "mac")
    }
    attention_rows = {
        r["owner_minutes_per_day"]: r for r in rows
        if r["portfolio"] == "one_pgx" and r["offered_hours_per_day"] == REPORT_HOURS
        and r["target_years"] == REPORT_YEARS
    }
    attention_prose = "; ".join(
        f"{minutes} minutes every day average {money(attention_rows[minutes]['owner_hours_per_month'])} hours/month, "
        f"worth EUR{money(attention_rows[minutes]['owner_time_value_eur_per_month'])}"
        for minutes in REPORT_OWNER_MINUTES if minutes
    )
    example_prose = []
    fee_sources = []
    for example in cfg["service_order_examples"]:
        price = dec(example["customer_price_eur_equivalent_assumption"])
        variable = dec(example["non_power_variable_cost_eur_assumption"])
        fee = dec(example["fee_fraction"])
        contribution = price * (1 - fee) - variable
        example_prose.append(
            f"`{example['name']}` assumes a EUR{money(price)}-equivalent customer price, "
            f"a {number(fee * 100)}% platform share and EUR{money(variable)} of non-power variable "
            f"cost per accepted paid order, leaving EUR{money(contribution)} contribution."
        )
        fee_sources.append(f"[{example.get('fee_source_label', example['name'])}]({example['fee_source']})")
    hours_cases = "/".join(number(x) for x in cfg["offered_hours_per_day"])
    year_cases = "/".join(number(x) for x in cfg["capital_recovery_years"])
    lines = [
        "# Required income with a daily owner check", "",
        f"Generated from [inputs](economics-inputs.json); research date {cfg['research_date']}. This is a threshold calculation, not a prediction of Sogni, Lithi, NEAR or Apify revenue.", "",
        "## Assumptions", "",
        f"Baseline electricity EUR {number(b['electricity']['eur_per_kwh_gross'])}/kWh, PGX {number(b['pgx']['idle_w_assumption'])}/{number(b['pgx']['load_w_assumption'])} W and Mac {number(b['mac']['idle_w_assumption'])}/{number(b['mac']['load_w_assumption'])} W idle/active, all unmeasured. Use {number(active * 100)}% activity for power only: {number(mean_w['pgx'])} W per PGX and {number(mean_w['mac'])} W per Mac. No paid utilization is inferred. The free window includes waiting and drain; personal-use energy outside it is excluded. Standing charges already paid by the household are excluded.", "",
        f"The cash threshold adds capital recovery, electricity and an illustrative EUR{money(dec(cfg['fixed_agent_budget_eur_per_month_assumption']))}/month incremental agent budget. A separate column values owner attention at EUR{money(dec(cfg['owner_eur_per_hour_assumption']))}/hour. Daily minutes are for the entire selected portfolio, not each device. Under that valuation, {attention_prose}. Existing subscriptions are not automatically new costs.", "",
        "Initial development, route-specific license acquisition, Upgrade and transaction costs, staking, repairs, additional internet and exceptional support are excluded. Add applicable costs once before an investment decision. No tax effect, VAT refund, resale or token-price growth is included. These thresholds are lower bounds before excluded costs. An operating year starts after admission, not on purchase; delayed settlement extends calendar recovery.", "",
        "Thresholds are after the platform revenue share but before unmodelled withdrawal/conversion fees. Once actual fee amounts are known, either add them once to the targets and compare before-fee payouts, or deduct them once from payouts and compare with the current targets; do not do both.", "",
        f"## {REPORT_YEARS}-year targets at {REPORT_HOURS} offered hours/day", "",
        "Required worker payout is after the platform share, before unmodelled withdrawal/conversion fees and before the operating expenses shown here. Use payout statements to distinguish the before-fee amount from the net receipt; points and provisional token estimates do not establish recovery.", "",
        "| Capital target | Capital EUR | Power EUR/month | Cash payout needed EUR/month | With 5 min/day valued EUR/month | With 15 min/day valued EUR/month |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, _, _, capital in portfolios(b):
        subset = {r["owner_minutes_per_day"]: r for r in rows if r["portfolio"] == name and r["offered_hours_per_day"] == REPORT_HOURS and r["target_years"] == REPORT_YEARS}
        r = subset[0]
        lines.append(f"| {name} | {money(capital)} | {money(r['electricity_eur_per_month'])} | {money(r['required_worker_cash_payout_eur_per_month'])} | {money(subset[5]['required_worker_payout_with_time_eur_per_month'])} | {money(subset[15]['required_worker_payout_with_time_eur_per_month'])} |")
    lines += ["", f"Mac net/gross are alternative capital bases. The PGX basis is the user's EUR{money(dec(b['pgx']['purchase_cost_eur_user_basis']))} statement; a combined net-Mac target is not a verified all-net invoice total. One-PGX cost is half the pair's stated cost, an allocation rather than an individual invoice. Full {hours_cases}-hour and {year_cases}-year cases are in [economics.csv](economics.csv).", "", "## Accepted-order examples", "", "Illustration only. " + " ".join(example_prose), "", "The variable allowance covers per-order platform/API/storage/retry costs and excludes physical electricity already counted separately. No customer demand, conversion, capacity or these prices/costs are established. Failed attempts, revisions and refunds beyond the allowance increase the required count.", "", "| Example | Capital target | Owner min/day | Contribution/order EUR | Monthly target EUR | Accepted paid orders/month |", "| --- | --- | ---: | ---: | ---: | ---: |"]
    for r in orders:
        lines.append(f"| {r['example']} | {r['portfolio']} | {r['owner_minutes_per_day']} | {money(r['contribution_per_accepted_order_eur'])} | {money(r['monthly_target_after_variable_costs_eur'])} | {r['required_accepted_paid_orders_per_month']} |")
    lines += ["", "Apify's non-power variable allowance must cover its platform costs as well as external service costs; the revenue share does not pay those for the creator. Ordinary free-plan runs and promotional-credit rules must be treated according to actual platform billing. NEAR's fee is not a guarantee of acceptance or German payout approval. These calculations are for completed paid service work, not permission to bid, accept a job or publish a listing.", "", "Sources: " + ", ".join(fee_sources + ["[baseline input provenance](../inputs-and-provenance.md)"]) + ".", "", "## Reproduce", "", "```sh", "python3 economics.py --check --write", "```", "", f"The CSV files and this report are deterministic. Edit economics-inputs.json or the shared baseline, then regenerate. The focused report requires the scenario grids to retain {REPORT_HOURS} offered hours/day, {REPORT_YEARS} recovery year and owner-minute values {', '.join(str(x) for x in REPORT_OWNER_MINUTES)}; validation rejects missing anchors. Additional scenarios may be added to the CSV grids. Prose assumptions and order contributions are generated from the current inputs.", ""]
    return "\n".join(lines)


def check(cfg, b, rows, orders):
    assert len(rows) == len(portfolios(b)) * len(cfg["offered_hours_per_day"]) * len(cfg["capital_recovery_years"]) * len(cfg["owner_minutes_per_day"])
    assert len(orders) == len(ORDER_PORTFOLIOS) * len(ORDER_OWNER_MINUTES) * len(cfg["service_order_examples"])
    one = next(r for r in rows if r["portfolio"] == "pgx_pair" and r["offered_hours_per_day"] == 12 and r["target_years"] == 1 and r["owner_minutes_per_day"] == 0)
    five = next(r for r in rows if r["portfolio"] == "pgx_pair" and r["offered_hours_per_day"] == 12 and r["target_years"] == 1 and r["owner_minutes_per_day"] == 5)
    # Keep the independent fixed arithmetic oracle for its original input fixture.
    fixture = [
        (b["electricity"]["eur_per_kwh_gross"], ".2994"),
        (b["pgx"]["idle_w_assumption"], "40"),
        (b["pgx"]["load_w_assumption"], "150"),
        (b["pgx"]["purchase_cost_eur_user_basis"], "10900"),
        (cfg["active_fraction_for_power_only"], ".5"),
        (cfg["fixed_agent_budget_eur_per_month_assumption"], "10"),
    ]
    if all(dec(value) == D(expected) for value, expected in fixture):
        assert one["electricity_eur_per_month"] == D("20.76339")
        assert abs(one["required_worker_cash_payout_eur_per_month"] - D("939.0967233333333333333333333")) < D("0.0000001")
    if dec(cfg["owner_eur_per_hour_assumption"]) == D("60"):
        assert abs(five["owner_time_value_eur_per_month"] - D("152.0833333333333333333333333")) < D("0.0000001")
    for minutes in cfg["owner_minutes_per_day"]:
        assert len({r["owner_time_value_eur_per_month"] for r in rows if r["owner_minutes_per_day"] == minutes}) == 1
    for r in orders:
        n = r["required_accepted_paid_orders_per_month"]
        unit = r["contribution_per_accepted_order_eur"]
        target = r["monthly_target_after_variable_costs_eur"]
        assert n * unit >= target and (n - 1) * unit < target
    print("Passed scenario counts, applicable fixed arithmetic, portfolio attention allocation and minimal whole-order target checks.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cfg, baseline = read_inputs()
    rows, orders = calculate(cfg, baseline)
    if args.check:
        check(cfg, baseline, rows, orders)
    if args.write:
        write_csv("economics.csv", rows)
        write_csv("service-order-targets.csv", orders)
        (HERE / "economics.md").write_text(report(cfg, baseline, rows, orders))
        print(f"Wrote {len(rows)} revenue targets and {len(orders)} accepted-order examples.")
    if not args.write and not args.check:
        print(report(cfg, baseline, rows, orders))


if __name__ == "__main__":
    main()
